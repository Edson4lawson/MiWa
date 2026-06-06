module.exports = {
  apps: [
    {
      name: 'miwa-frontend',
      script: 'npm.cmd',
      args: 'run dev -- --port 3000',
      cwd: './frontend',
      watch: false,
      interpreter: 'none',
      env: {
        NODE_ENV: 'development'
      }
    },
    {
      name: 'miwa-backend',
      script: 'php',
      args: 'artisan serve --port 8003',
      cwd: './backend',
      interpreter: 'none',
      watch: false
    },
    {
      name: 'miwa-ai-core',
      script: '.venv/Scripts/python.exe',
      args: 'ai/main_db_simple.py',
      cwd: '.',
      interpreter: 'none',
      watch: ['ai']
    }
  ]
};
