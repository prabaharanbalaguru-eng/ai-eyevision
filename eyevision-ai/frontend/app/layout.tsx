import type { Metadata } from 'next';
import './styles.css';
export const metadata: Metadata = { title: 'EyeVision AI', description: 'Research-first eye screening workflow' };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body>{children}</body></html>; }
