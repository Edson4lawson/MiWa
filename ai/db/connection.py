"""
MiWa — Connexion Base de Données avec Connection Pooling Pur Python
Remplace SQLAlchemy pour fonctionner sans dépendances externes supplémentaires,
tout en assurant la réutilisation des connexions et la gestion de la reconnexion automatique.
"""
import os
import queue
import logging
from contextlib import contextmanager
import pymysql
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger("miwa.db")

# ──────────────────────────────────────────────────────────────────────────────
# Configuration
# ──────────────────────────────────────────────────────────────────────────────

DB_HOST     = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT     = int(os.getenv("DB_PORT", 3306))
DB_USER     = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME     = os.getenv("DB_NAME", "MIWa")

# ──────────────────────────────────────────────────────────────────────────────
# Pool de Connexions PyMySQL
# ──────────────────────────────────────────────────────────────────────────────

class PyMySQLConnectionPool:
    def __init__(self, size: int = 5):
        self.size = size
        self.pool = queue.Queue(maxsize=size)
        logger.info(f"🌀 Initialisation du pool de connexions (taille={size}) pour {DB_HOST}:{DB_PORT}/{DB_NAME}...")
        for i in range(size):
            try:
                conn = self._create_connection()
                self.pool.put(conn)
            except Exception as e:
                logger.error(f"❌ Impossible de créer la connexion {i} du pool : {e}")

    def _create_connection(self):
        """Crée une nouvelle connexion brute à MySQL."""
        return pymysql.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor,
            connect_timeout=10
        )

    @contextmanager
    def get_connection(self):
        """
        Obtient une connexion du pool, vérifie sa validité (ping) et la retourne à la fin.
        """
        conn = None
        try:
            # Récupère une connexion avec un timeout de 10s
            conn = self.pool.get(timeout=10)
            
            # Vérifie et reconnecte si la connexion a expiré (ping pre-check)
            conn.ping(reconnect=True)
            yield conn
        except queue.Empty:
            logger.warning("⚠️ Pool de connexions saturé, création d'une connexion temporaire")
            temp_conn = self._create_connection()
            try:
                yield temp_conn
            finally:
                temp_conn.close()
        except Exception as e:
            logger.error(f"❌ Erreur lors de l'utilisation d'une connexion du pool : {e}")
            if conn:
                try:
                    conn.close()
                except:
                    pass
                conn = None # Forcer la récréation
            raise
        finally:
            if conn:
                # Remet la connexion fonctionnelle dans le pool
                try:
                    self.pool.put(conn, block=False)
                except queue.Full:
                    # Ne devrait pas arriver, mais ferme au cas où
                    conn.close()


# Pool global (Singleton)
_pool = None

def get_pool():
    global _pool
    if _pool is None:
        _pool = PyMySQLConnectionPool(size=5)
    return _pool


@contextmanager
def get_db_session():
    """
    Context manager compatible avec la signature pour récupérer une connexion/session.
    """
    pool = get_pool()
    with pool.get_connection() as conn:
        yield conn


def execute_query(sql: str, params: dict = None) -> list:
    """
    Exécute une requête SQL et retourne les résultats sous forme de liste de dicts.
    """
    with get_db_session() as conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.fetchall()


def test_connection() -> bool:
    """Teste la connexion à la base de données."""
    try:
        result = execute_query("SELECT 1 as ping")
        is_ok = len(result) > 0
        if is_ok:
            logger.info("✅ Connexion DB opérationnelle (ping OK)")
        return is_ok
    except Exception as e:
        logger.error(f"❌ Connexion DB échouée : {e}")
        return False
