const BASE_URL = 'http://localhost:5000/api';

async function apiRequest(endpoint, options = {}) {
    const token = localStorage.getItem('token');
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers,
    };

    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }

    const config = {
        ...options,
        headers,
    };

    try {
        const response = await fetch(`${BASE_URL}${endpoint}`, config);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.message || 'Something went wrong');
        }
        
        return data;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

const API = {
    auth: {
        login: (credentials) => apiRequest('/auth/login', { method: 'POST', body: JSON.stringify(credentials) }),
        register: (userData) => apiRequest('/auth/register', { method: 'POST', body: JSON.stringify(userData) }),
        getMe: () => apiRequest('/auth/me'),
    },
    products: {
        getAll: (category) => apiRequest(`/products/${category ? `?category=${category}` : ''}`),
        getOne: (id) => apiRequest(`/products/${id}`),
        create: (product) => apiRequest('/products/', { method: 'POST', body: JSON.stringify(product) }),
        addReview: (productId, data) => apiRequest(`/products/${productId}/reviews`, { method: 'POST', body: JSON.stringify(data) }),
    },
    cart: {
        get: () => apiRequest('/cart/'),
        add: (productId, quantity = 1) => apiRequest('/cart/', { method: 'POST', body: JSON.stringify({ product_id: productId, quantity }) }),
        remove: (id) => apiRequest(`/cart/${id}`, { method: 'DELETE' }),
        checkout: (data) => apiRequest('/cart/checkout', { method: 'POST', body: JSON.stringify(data) }),
    },
    user: {
        getAddresses: () => apiRequest('/user/addresses'),
        addAddress: (data) => apiRequest('/user/addresses', { method: 'POST', body: JSON.stringify(data) }),
        getOrders: () => apiRequest('/user/orders')
    },
    promo: {
        getAll: () => apiRequest('/promo/'),
    }
};
