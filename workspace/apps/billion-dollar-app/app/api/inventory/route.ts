import { NextResponse } from 'next/server';
import fs from 'fs';
import path from 'path';

export async function GET() {
    try {
        const invPath = path.join(process.cwd(), '..', 'cctv-intelligence', 'inventory.json');

        if (!fs.existsSync(invPath)) {
            return NextResponse.json({ items: {}, status: 'initializing' });
        }

        const data = fs.readFileSync(invPath, 'utf8');
        const inventory = JSON.parse(data);

        return NextResponse.json(inventory);
    } catch (error) {
        console.error('Failed to read inventory:', error);
        return NextResponse.json({ items: {}, error: 'Failed to read data' }, { status: 500 });
    }
}
