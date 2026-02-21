'use client';

import React, { useEffect, useState } from 'react';

interface InventoryData {
    items: Record<string, number>;
    last_updated: string;
    status: string;
}

export default function InventoryLedger() {
    const [data, setData] = useState<InventoryData | null>(null);
    const [loading, setLoading] = useState(true);

    const fetchInventory = async () => {
        try {
            const res = await fetch('/api/inventory');
            const json = await res.json();
            setData(json);
            setLoading(false);
        } catch (err) {
            console.error('Failed to fetch inventory');
        }
    };

    useEffect(() => {
        fetchInventory();
        const interval = setInterval(fetchInventory, 5000);
        return () => clearInterval(interval);
    }, []);

    if (loading) return null;

    const items = data?.items || {};
    const hasItems = Object.keys(items).length > 0;

    return (
        <div className="max-w-7xl mx-auto px-6 py-12 border-t border-white/5">
            <div className="flex flex-col md:flex-row items-center justify-between mb-8">
                <div>
                    <h2 className="text-3xl font-black tracking-tight">AUTONOMOUS_INVENTORY</h2>
                    <p className="text-gray-400">Computer Vision shelf-stock analysis (v2.0 Beta).</p>
                </div>
                <div className="text-xs font-mono text-gray-500 uppercase">
                    Last Scan: {data?.last_updated || 'N/A'}
                </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                {hasItems ? (
                    Object.entries(items).map(([name, count]) => (
                        <div key={name} className="glass-card p-6 flex items-center justify-between border-white/10 hover:border-blue-500/30 transition-all group">
                            <div>
                                <div className="text-gray-500 text-[10px] font-bold uppercase tracking-widest mb-1">{name.split('/')[0]}</div>
                                <div className="text-lg font-bold group-hover:text-blue-400 transition-colors">
                                    {name.includes('/') ? name.split('/')[1].replace('(', '').replace(')', '') : name}
                                </div>
                            </div>
                            <div className="text-3xl font-black text-white/50 group-hover:text-white transition-colors">
                                {count}
                            </div>
                        </div>
                    ))
                ) : (
                    <div className="col-span-full glass-card p-12 text-center text-gray-500 italic">
                        Waiting for AI Stock-Agent to identify shelf items...
                    </div>
                )}
            </div>

            <div className="mt-8 flex items-center space-x-4">
                <div className="h-[1px] flex-grow bg-white/5" />
                <div className="text-[10px] font-bold text-gray-600 uppercase tracking-[0.3em]">
                    End of Live Ledger
                </div>
                <div className="h-[1px] flex-grow bg-white/5" />
            </div>
        </div>
    );
}
