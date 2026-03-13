<?php
/**
 * SERVEUR BRIDGE PHP (Sert de passerelle entre le Frontend et l'IA Python)
 */

// Configuration des en-têtes CORS pour autoriser les requêtes du frontend (Vite)
header("Access-Control-Allow-Origin: *");
header("Access-Control-Allow-Methods: POST, GET, OPTIONS");
header("Access-Control-Allow-Headers: Content-Type");

// Gestion des requêtes de prévalidation (pre-flight) OPTIONS
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    exit;
}

// Récupération du chemin de l'URL
$path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);

/**
 * Route : Test de santé du serveur
 */
if ($path === '/api/health') {
    echo json_encode(["status" => "ok"]);
    exit;
}

/**
 * Route : Génération du planning de voyage
 */
if ($path === '/api/plan') {
    // Lecture des données JSON envoyées par le frontend
    $data = json_decode(file_get_contents('php://input'), true);
    
    // Extraction des paramètres ou valeurs par défaut
    $budget = $data['budget'] ?? 1000;
    $duration = $data['duration'] ?? 3;
    $preferences = json_encode($data['preferences'] ?? ["Culture"]);
    $premium = ($data['premium'] ?? false) ? 'true' : 'false';
    $include_cat_b = ($data['include_cat_b'] ?? true) ? 'true' : 'false';

    // Construction de la commande système pour appeler l'IA en Python
    $command = "python ai/planner.py $budget $duration \"$preferences\" $premium $include_cat_b";
    
    // Log de la commande pour le débogage
    file_put_contents('cmd.log', $command . PHP_EOL, FILE_APPEND);
    
    // Exécution du script Python et récupération du résultat JSON
    $output = shell_exec($command);
    
    // Envoi de la réponse JSON au frontend
    header('Content-Type: application/json');
    echo $output;
} else {
    // Route non trouvée
    header("HTTP/1.1 404 Not Found");
    echo json_encode(["error" => "Route non trouvée"]);
}
?>
