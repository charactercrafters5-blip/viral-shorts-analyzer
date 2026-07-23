import Head from 'next/head';
import Link from 'next/link';

export default function Dashboard() {
  return (
    <>
      <Head>
        <title>Dashboard - Viral Shorts Analyzer</title>
      </Head>

      <div className="min-h-screen bg-gray-100">
        <nav className="bg-white shadow">
          <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
            <h1 className="text-2xl font-bold text-blue-600">Viral Shorts Analyzer</h1>
            <div className="space-x-4">
              <Link href="/" className="text-gray-600 hover:text-gray-900">Home</Link>
              <Link href="/analytics" className="text-gray-600 hover:text-gray-900">Analytics</Link>
              <Link href="/trends" className="text-gray-600 hover:text-gray-900">Trends</Link>
            </div>
          </div>
        </nav>

        <main className="max-w-7xl mx-auto px-4 py-8">
          <h2 className="text-3xl font-bold mb-8">Dashboard</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
            {[
              { label: 'Videos Analyzed', value: '2,543', icon: '🎬' },
              { label: 'Avg Virality Score', value: '72.5', icon: '⭐' },
              { label: 'Trending Topics', value: '148', icon: '📈' },
              { label: 'Active Creators', value: '856', icon: '👥' }
            ].map((stat, i) => (
              <div key={i} className="bg-white p-6 rounded-lg shadow">
                <div className="text-3xl mb-2">{stat.icon}</div>
                <div className="text-gray-600 text-sm">{stat.label}</div>
                <div className="text-2xl font-bold text-gray-900">{stat.value}</div>
              </div>
            ))}
          </div>

          <div className="bg-white p-6 rounded-lg shadow">
            <h3 className="text-xl font-bold mb-4">Recent Analyses</h3>
            <p className="text-gray-600">Dashboard content coming soon...</p>
          </div>
        </main>
      </div>
    </>
  );
}