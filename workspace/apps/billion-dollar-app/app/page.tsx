import React from 'react';
import StoreIntelligence from './components/StoreIntelligence';
import InventoryLedger from './components/InventoryLedger';
import MediaCommandCenter from './components/MediaCommandCenter';

export default function Home() {
  return (
    <main className="min-h-screen bg-[#0a0a0a] text-white selection:bg-blue-500/30">
      {/* Navigation */}
      <nav className="fixed top-0 w-full z-50 px-6 py-4">
        <div className="max-w-7xl mx-auto flex items-center justify-between glass-card px-8 py-3">
          <div className="text-2xl font-bold tracking-tighter glow-text">ULTRA_OS</div>
          <div className="hidden md:flex space-x-8 text-sm font-medium text-gray-400">
            <a href="#" className="hover:text-white transition-colors">Technology</a>
            <a href="#" className="hover:text-white transition-colors">Security</a>
            <a href="#" className="hover:text-white transition-colors">Intelligence</a>
          </div>
          <button className="bg-blue-600 hover:bg-blue-500 px-5 py-2 rounded-full text-sm font-semibold transition-all hover:scale-105 active:scale-95">
            Get Started
          </button>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="relative pt-32 pb-20 px-6 overflow-hidden">
        <div className="absolute top-0 left-1/2 -translate-x-1/2 w-full h-[600px] bg-gradient-to-b from-blue-600/10 to-transparent blur-3xl rounded-full" />

        <div className="max-w-7xl mx-auto relative text-center">
          <h1 className="text-6xl md:text-8xl font-black tracking-tight mb-8 leading-[1.1]">
            The <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 via-purple-400 to-indigo-400 animate-gradient">Future</span> of <br />
            Digital Sovereignty.
          </h1>
          <p className="text-xl md:text-2xl text-gray-400 max-w-2xl mx-auto mb-12">
            Experience the world's first AI-integrated infrastructure. Built for performance, secured by intelligence, and deployed at the edge.
          </p>
          <div className="flex flex-col md:flex-row items-center justify-center gap-6">
            <a
              href="#dashboard"
              className="w-full md:w-auto bg-white text-black px-10 py-4 rounded-2xl font-bold text-lg hover:bg-gray-200 transition-all shadow-xl shadow-white/5 text-center"
            >
              Launch Dashboard
            </a>
            <button className="w-full md:w-auto glass-card px-10 py-4 rounded-2xl font-bold text-lg hover:bg-white/5 transition-all">
              Read Technical Paper
            </button>
          </div>
        </div>
      </section>

      {/* NEW: Intelligence Suite */}
      <section id="dashboard" className="scroll-mt-24 space-y-12">
        <MediaCommandCenter />
        <StoreIntelligence />
        <InventoryLedger />
      </section>

      {/* Features Grid */}
      <section className="py-24 px-6 relative">
        <div className="max-w-7xl mx-auto">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="glass-card p-10 hover:border-blue-500/50 transition-colors group">
              <div className="w-12 h-12 bg-blue-500/20 rounded-xl mb-6 flex items-center justify-center group-hover:bg-blue-500/40 transition-colors">
                <svg className="w-6 h-6 text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 10V3L4 14h7v7l9-11h-7z" /></svg>
              </div>
              <h3 className="text-2xl font-bold mb-4">Warp-Speed Delivery</h3>
              <p className="text-gray-400 leading-relaxed">
                Global edge deployment ensures your users experience sub-50ms latency, regardless of where they are on the planet.
              </p>
            </div>

            <div className="glass-card p-10 hover:border-purple-500/50 transition-colors group">
              <div className="w-12 h-12 bg-purple-500/20 rounded-xl mb-6 flex items-center justify-center group-hover:bg-purple-500/40 transition-colors">
                <svg className="w-6 h-6 text-purple-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" /></svg>
              </div>
              <h3 className="text-2xl font-bold mb-4">Hardened Security</h3>
              <p className="text-gray-400 leading-relaxed">
                Integrated audit workflows powered by your own Hacking Environment. Secure your code before it reaches production.
              </p>
            </div>

            <div className="glass-card p-10 hover:border-indigo-500/50 transition-colors group">
              <div className="w-12 h-12 bg-indigo-500/20 rounded-xl mb-6 flex items-center justify-center group-hover:bg-indigo-500/40 transition-colors">
                <svg className="w-6 h-6 text-indigo-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9.75 17L9 12l.75-5M14.25 17l.75-5-.75-5M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>
              </div>
              <h3 className="text-2xl font-bold mb-4">AI-First Logic</h3>
              <p className="text-gray-400 leading-relaxed">
                Harness the power of autonomous agents to moderate content, optimize routes, and predict user needs in real-time.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-20 border-t border-white/5 px-6">
        <div className="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center text-gray-500 text-sm">
          <div className="mb-4 md:mb-0">&copy; 2026 ULTRA_OS ECOSYSTEM. ALL RIGHTS RESERVED.</div>
          <div className="flex space-x-6">
            <a href="#" className="hover:text-white">Privacy</a>
            <a href="#" className="hover:text-white">Terms</a>
            <a href="#" className="hover:text-white">Contact</a>
          </div>
        </div>
      </footer>
    </main>
  );
}
