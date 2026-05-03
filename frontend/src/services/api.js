/**
 * MiWa API Service
 * Standardized fetch wrapper for premium dashboard communication.
 */

const BASE_URL = 'http://localhost:8003/api';

export const api = {
    get: (endpoint) => request(endpoint, 'GET'),
    post: (endpoint, data) => request(endpoint, 'POST', data),
    put: (endpoint, data) => request(endpoint, 'PUT', data),
    delete: (endpoint) => request(endpoint, 'DELETE'),
};

async function request(endpoint, method = 'GET', data = null) {
    const token = localStorage.getItem('admin_token');
    
    // Auto-redirect if token is missing and we're not on the login page
    if (!token && !window.location.pathname.includes('/admin/login')) {
        window.location.href = '/admin/login';
        return;
    }

    const headers = {
        'Accept': 'application/json',
        'Authorization': `Bearer ${token}`,
    };

    if (data) {
        headers['Content-Type'] = 'application/json';
    }

    try {
        const response = await fetch(`${BASE_URL}${endpoint}`, {
            method,
            headers,
            body: data ? JSON.stringify(data) : null,
        });

        // Global 401 Handling (Session Expired)
        if (response.status === 401) {
            console.error('Session expirer ou Unauthorized (401)');
            localStorage.removeItem('admin_token');
            localStorage.removeItem('admin_user');
            window.location.href = '/admin/login?error=session_expired';
            return;
        }

        // Global 403 Handling (Forbidden)
        if (response.status === 403) {
            console.error('Accès refusé (403)');
            // window.location.href = '/admin/unauthorized'; // Optional
        }

        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            throw new Error(errorData.message || `API Error: ${response.status}`);
        }

        return await response.json();
    } catch (err) {
        console.error(`API Request Failed [${method} ${endpoint}]:`, err);
        throw err;
    }
}
