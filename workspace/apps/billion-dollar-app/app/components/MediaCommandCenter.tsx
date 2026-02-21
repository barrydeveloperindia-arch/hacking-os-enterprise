"use client";

import React, { useState, useEffect } from 'react';

const MediaCommandCenter = () => {
    const [status, setStatus] = useState("SYNCING");
    const [episodes, setEpisodes] = useState([
        { id: "INF_001", title: "The Infinia Rejection", status: "READY_TO_RENDER", type: "Reel" },
        { id: "INF_002", title: "33% Arbitrage Math", status: "SCRIPTED", type: "Reel" },
        { id: "INF_003", title: "The Nodal Officer Hack", status: "SCRIPTED", type: "Reel" }
    ]);

    return (
        <section className="py-20 px-6">
            <div className="max-w-7xl mx-auto">
                <div className="flex items-center justify-between mb-12">
                    <div>
                        <h2 className="text-4xl font-black mb-2 flex items-center gap-4">
                            MEDIA_COMMAND <span className="text-sm font-mono bg-yellow-500/10 text-yellow-500 px-3 py-1 rounded-full border border-yellow-500/20">THE_GILDED_MILE_v1.0</span>
                        </h2>
                        <p className="text-gray-400">Autonomous Content Production & Brand Intelligence</p>
                    </div>
                    <div className="text-right">
                        <div className="text-xs font-mono text-gray-500 mb-1">ENGINE_STATUS</div>
                        <div className="flex items-center justify-end gap-2 text-green-400 font-bold">
                            <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
                            LIVE_AUTOPILOT
                        </div>
                    </div>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
                    {/* Brand Overview */}
                    <div className="lg:col-span-1 glass-card p-8 bg-gradient-to-br from-yellow-500/5 to-transparent">
                        <div className="flex items-center gap-4 mb-8">
                            <div className="w-16 h-16 rounded-full bg-gradient-to-tr from-yellow-600 to-yellow-400 p-[2px]">
                                <div className="w-full h-full rounded-full bg-black flex items-center justify-center font-bold text-2xl text-yellow-500">GM</div>
                            </div>
                            <div>
                                <h3 className="text-xl font-bold text-yellow-500">The Gilded Mile</h3>
                                <p className="text-xs text-gray-500">Elite Financial Hacking</p>
                            </div>
                        </div>

                        <div className="space-y-6">
                            <div>
                                <div className="text-xs text-gray-500 uppercase tracking-widest mb-2">Social_Handles</div>
                                <div className="flex flex-col gap-2">
                                    <div className="flex justify-between items-center text-sm border-b border-white/5 pb-2">
                                        <span className="text-gray-400">Instagram</span>
                                        <span className="text-green-500">@thegildedmile</span>
                                    </div>
                                    <div className="flex justify-between items-center text-sm border-b border-white/5 pb-2">
                                        <span className="text-gray-400">YouTube</span>
                                        <span className="text-green-500">@thegildedmile</span>
                                    </div>
                                </div>
                            </div>

                            <div>
                                <div className="text-xs text-gray-500 uppercase tracking-widest mb-2">Core_Aesthetics</div>
                                <div className="flex flex-wrap gap-2">
                                    <span className="text-[10px] bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">Clean-Shaven</span>
                                    <span className="text-[10px] bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">Gold/Marble</span>
                                    <span className="text-[10px] bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">Prabhat (Male)</span>
                                </div>
                            </div>
                        </div>
                    </div>

                    {/* Production Queue */}
                    <div className="lg:col-span-2 glass-card p-8 overflow-hidden relative">
                        <div className="absolute top-0 right-0 p-4 opacity-10">
                            <svg className="w-40 h-40 text-yellow-500" fill="currentColor" viewBox="0 0 24 24"><path d="Step Id: 21 3L3 21h18L21 3H3zm16 16H5V5h14v12zM7 7h10v2H7V7zm0 4h10v2H7v-2zm0 4h7v2H7v-2z" /></svg>
                        </div>

                        <h3 className="text-xl font-bold mb-6">Production_Queue</h3>

                        <div className="space-y-4">
                            {episodes.map((ep, idx) => (
                                <div key={idx} className="flex items-center justify-between p-4 bg-white/5 border border-white/10 rounded-xl hover:border-yellow-500/30 transition-all group">
                                    <div className="flex items-center gap-4">
                                        <div className="w-10 h-10 bg-yellow-500/10 rounded-lg flex items-center justify-center text-yellow-500 font-mono text-xs">
                                            {ep.id}
                                        </div>
                                        <div>
                                            <div className="text-sm font-bold group-hover:text-yellow-500 transition-colors">{ep.title}</div>
                                            <div className="text-[10px] text-gray-500 uppercase tracking-tighter">{ep.type} CONTENT</div>
                                        </div>
                                    </div>
                                    <div className="flex items-center gap-6">
                                        <div className="text-right">
                                            <div className={`text-[10px] font-bold ${ep.status === 'READY_TO_RENDER' ? 'text-green-500' : 'text-blue-500'}`}>
                                                {ep.status}
                                            </div>
                                            <div className="text-[9px] text-gray-600 font-mono">STEP_04: SYNCING</div>
                                        </div>
                                        <button className="bg-yellow-500 hover:bg-yellow-400 text-black px-4 py-1.5 rounded-lg text-[11px] font-bold transition-transform active:scale-95 shadow-lg shadow-yellow-500/20">
                                            TRIGGER RENDER
                                        </button>
                                    </div>
                                </div>
                            ))}
                        </div>

                        <div className="mt-8 p-4 bg-blue-500/10 border border-blue-500/20 rounded-xl flex items-center justify-between">
                            <div className="flex items-center gap-3">
                                <div className="animate-spin text-blue-500">
                                    <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24"><circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle><path className="opacity-75" fill="currentColor" d="Step Id: 4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg>
                                </div>
                                <span className="text-sm text-blue-200">System is downloading AI Weights (6% - 13m remaining)</span>
                            </div>
                            <div className="text-[10px] font-mono text-blue-400">50 Mbps CONNECTION</div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    );
};

export default MediaCommandCenter;
