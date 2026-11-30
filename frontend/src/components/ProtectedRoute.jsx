import React from 'react';
import { Navigate } from 'react-router-dom';
import { useAuthStore } from '../store/auth';

const ProtectedRoute = ({ children }) => {
    const { token, loading } = useAuthStore();
    if (loading) return <div className="min-h-screen flex items-center justify-center text-gray-400">Loading…</div>;
    if (!token) return <Navigate to="/login" replace />;
    return children;
};

export default ProtectedRoute;
