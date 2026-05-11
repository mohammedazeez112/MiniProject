const Auth = {
    saveSession: (token, user) => {
        localStorage.setItem('token', token);
        localStorage.setItem('user', JSON.stringify(user));
    },
    logout: () => {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = '/pages/login.html';
    },
    getUser: () => {
        const user = localStorage.getItem('user');
        return user ? JSON.parse(user) : null;
    },
    isAuthenticated: () => {
        return !!localStorage.getItem('token');
    },
    isAdmin: () => {
        const user = Auth.getUser();
        return user && user.is_admin;
    },
    updateUI: () => {
        const authLinks = document.getElementById('auth-links');
        if (!authLinks) return;

        if (Auth.isAuthenticated()) {
            const user = Auth.getUser();
            authLinks.innerHTML = `
                <li><a href="/pages/cart.html">Cart</a></li>
                <li><a href="/pages/orders.html">Orders</a></li>
                ${user.is_admin ? '<li><a href="/pages/admin.html">Admin</a></li>' : ''}
                <li><a href="#" id="logout-btn">Logout (${user.username})</a></li>
            `;
            document.getElementById('logout-btn').addEventListener('click', (e) => {
                e.preventDefault();
                Auth.logout();
            });
        } else {
            authLinks.innerHTML = `
                <li><a href="/pages/login.html">Login</a></li>
                <li><a href="/pages/register.html" class="btn btn-primary">Sign Up</a></li>
            `;
        }
    }
};

document.addEventListener('DOMContentLoaded', Auth.updateUI);
