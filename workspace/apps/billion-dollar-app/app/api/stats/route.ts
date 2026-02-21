import { NextResponse } from 'next/server';
import fs from 'fs';
import path from 'path';

export async function GET() {
    try {
        // The stats file is located in the cctv-intelligence folder within the workspace
        const statsPath = path.join(process.cwd(), '..', 'cctv-intelligence', 'store_stats.json');

        if (!fs.existsSync(statsPath)) {
            return NextResponse.json({ in: 0, out: 0, status: 'initializing' });
        }

        const data = fs.readFileSync(statsPath, 'utf8');
        const stats = JSON.parse(data);

        return NextResponse.json({ ...stats, status: 'live' });
    } catch (error) {
        console.error('Failed to read stats:', error);
        return NextResponse.json({ in: 0, out: 0, error: 'Failed to read data' }, { status: 500 });
    }
}
