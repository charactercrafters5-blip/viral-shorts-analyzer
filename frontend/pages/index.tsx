import Head from 'next/head';
import Link from 'next/link';

export default function Home() {
  return (
    <>
      <Head>
        <title>Viral Shorts Analyzer</title>
        <meta name="description" content="Analyze what makes short-form video content go viral" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
      </Head>

      <div className="min-h-screen bg-gradient-to-br from-blue-600 to-blue-800">
        <nav className="bg-blue-900 bg-opacity-50 backdrop-blur">
          <div className="max-w-7xl mx-auto px-4 py-4">
            <h1 className="text-white text-2xl font-bold">🎥 Viral Shorts Analyzer</h1>
          </div>
        </nav>

        <main className="max-w-7xl mx-auto px-4 py-12">
          <div className="text-center text-white mb-12">
            <h2 className="text-5xl font-bold mb-4">Understand What Goes Viral</h2>
            <p className="text-xl text-blue-100 mb-8">Analyze trends, predict virality, and optimize your content strategy</p>
            <div className="space-x-4">
              <Link href="/dashboard">
                <button className="bg-white text-blue-600 px-8 py-3 rounded-lg font-bold hover:bg-blue-50">Dashboard</button>
              </Link>
              <Link href="/analytics">
                <button className="bg-blue-500 text-white px-8 py-3 rounded-lg font-bold hover:bg-blue-400">Analytics</button>
              </Link>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
            {[
              { title: '📊 Trend Detection', desc: 'Identify trending topics and hashtags' },
              { title: '🎯 Virality Prediction', desc: 'ML-powered virality score prediction' },
              { title: '📈 Growth Analytics', desc: 'Track metrics and engagement patterns' }
            ].map((feature, i) => (
              <div key={i} className="bg-white bg-opacity-10 backdrop-blur p-6 rounded-lg text-white">
                <h3 className="text-xl font-bold mb-2">{feature.title}</h3>
                <p className="text-blue-100">{feature.desc}</p>
              </div>
            ))}
          </div>
        </main>
      </div>
    </>
  );
}