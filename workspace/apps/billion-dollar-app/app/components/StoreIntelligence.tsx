'use client';

import React, { useEffect, useState } from 'react';

interface Stats {
    in: number;
    out: number;
    date: string;
    status: string;
}

export default function StoreIntelligence() {
    const [stats, setStats] = useState<Stats | null>(null);
    const [loading, setLoading] = useState(true);

    const fetchStats = async () => {
        try {
            const res = await fetch('/api/stats');
            const data = await res.json();
            setStats(data);
            setLoading(false);
        } catch (err) {
            console.error('Failed to fetch store stats');
        }
    };

    useEffect(() => {
        fetchStats();
        const interval = setInterval(fetchStats, 5000); // Update every 5 seconds
        return () => clearInterval(interval);
    }, []);

    if (loading) return null;

    const footfall = stats ? stats.in : 0;
    const exitCount = stats ? stats.out : 0;
    const netCustomers = Math.max(0, footfall - exitCount);

    return (
        <div className="max-w-7xl mx-auto px-6 py-12">
            <div className="flex flex-col md:flex-row items-center justify-between mb-8">
                <div>
                    <h2 className="text-3xl font-black tracking-tight">STORE_INTELLIGENCE</h2>
                    <p className="text-gray-400">Live AI footfall monitoring from VIGI Channel 1.</p>
                </div>
                <div className="flex items-center space-x-2 glass-card px-4 py-2 border-green-500/30">
                    <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse" />
                    <span className="text-xs font-mono text-green-500 uppercase tracking-widest">System Live</span>
                </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                {/* Arrivals Card */}
                <div className="glass-card p-8 relative overflow-hidden group">
                    <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
                        <svg className="w-16 h-16 text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" />
                        </svg>
                    </div>
                    <span className="text-gray-400 text-sm font-semibold uppercase tracking-wider">Total Arrivals</span>
                    <div className="text-5xl font-black mt-2 glow-text">{footfall}</div>
                    <p className="text-xs text-gray-500 mt-4 font-mono">Real-time unique detections</p>
                </div>

                {/* Current Occupancy Card */}
                <div className="glass-card p-8 bg-gradient-to-br from-blue-600/10 to-transparent border-blue-500/30 relative overflow-hidden group">
                    <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
                        <svg className="w-16 h-16 text-indigo-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                        </svg>
                    </div>
                    <span className="text-gray-400 text-sm font-semibold uppercase tracking-wider">Net Customers</span>
                    <div className="text-5xl font-black mt-2 text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-indigo-400">{netCustomers}</div>
                    <p className="text-xs text-blue-500/70 mt-4 font-mono">Calculated conversion delta</p>
                </div>

                {/* Departures Card */}
                <div className="glass-card p-8 relative overflow-hidden group">
                    <div className="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
                        <svg className="w-16 h-16 text-purple-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
                        </svg>
                    </div>
                    <span className="text-gray-400 text-sm font-semibold uppercase tracking-wider">Total Departures</span>
                    <div className="text-5xl font-black mt-2">{exitCount}</div>
                    <p className="text-xs text-gray-500 mt-4 font-mono">Outbound tripwire triggers</p>
                </div>
            </div>
        </div>
    );
}
