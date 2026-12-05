import React, { useState, useEffect } from 'react';
import client from '../api/client';
import StatsCard from '../components/StatsCard';
import ExpensePieChart from '../components/Charts/ExpensePieChart';
import TrendLineChart from '../components/Charts/TrendLineChart';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await client.get('/dashboard/');
        setStats(response.data);
      } catch (error) {
        console.error('Failed to fetch dashboard stats', error);
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-purple-500"></div>
      </div>
    );
  }

  return (
    <div className="p-8 max-w-7xl mx-auto space-y-8 animate-in fade-in duration-500">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-white mb-2">Dashboard Overview</h1>
        <p className="text-gray-400">Welcome back! Here's your financial summary for this month.</p>
      </header>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <StatsCard 
          title="Total Income" 
          amount={stats?.total_income} 
          icon="💰" 
          type="income" 
        />
        <StatsCard 
          title="Total Expenses" 
          amount={stats?.total_expenses} 
          icon="💸" 
          type="expense" 
        />
        <StatsCard 
          title="Total Savings" 
          amount={stats?.total_savings} 
          icon="🏦" 
          type="savings" 
        />
      </div>

      {/* Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="glass-card p-6 h-80 flex flex-col">
          <h3 className="text-lg font-bold text-white mb-4">Monthly Trend</h3>
          <div className="flex-1 min-h-0">
            <TrendLineChart data={stats?.monthly_data} />
          </div>
        </div>
        <div className="glass-card p-6 h-80 flex flex-col">
          <h3 className="text-lg font-bold text-white mb-4">Expense Breakdown</h3>
          <div className="flex-1 min-h-0">
            <ExpensePieChart data={stats?.category_breakdown} />
          </div>
        </div>
      </div>

      {/* Recent Transactions */}
      <div className="glass-card p-6">
        <div className="flex justify-between items-center mb-6">
          <h3 className="text-lg font-bold text-white">Recent Transactions</h3>
          <button className="text-purple-400 hover:text-purple-300 text-sm font-medium">View All</button>
        </div>
        
        <div className="space-y-4">
          {stats?.recent_transactions?.length > 0 ? (
            stats.recent_transactions.map((tx) => (
              <div key={tx.id} className="flex items-center justify-between p-4 rounded-xl bg-white/5 hover:bg-white/10 transition-colors">
                <div className="flex items-center gap-4">
                  <div className="w-10 h-10 rounded-full flex items-center justify-center text-lg" style={{ backgroundColor: `${tx.category_detail?.color}20`, color: tx.category_detail?.color }}>
                    {tx.category_detail?.icon || '📦'}
                  </div>
                  <div>
                    <p className="font-medium text-white">{tx.description}</p>
                    <p className="text-xs text-gray-400">{new Date(tx.date).toLocaleDateString()}</p>
                  </div>
                </div>
                <div className={`font-bold ${tx.transaction_type === 'income' ? 'text-emerald-400' : 'text-white'}`}>
                  {tx.transaction_type === 'income' ? '+' : '-'}₹{tx.amount}
                </div>
              </div>
            ))
          ) : (
            <p className="text-gray-400 text-center py-4">No recent transactions found.</p>
          )}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
