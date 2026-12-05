import React from 'react';

const StatsCard = ({ title, amount, icon, type = 'neutral', trend = null }) => {
  const getGradient = () => {
    switch (type) {
      case 'income': return 'from-emerald-500/20 to-teal-500/20 border-emerald-500/30 text-emerald-400';
      case 'expense': return 'from-rose-500/20 to-pink-500/20 border-rose-500/30 text-rose-400';
      case 'savings': return 'from-purple-500/20 to-indigo-500/20 border-purple-500/30 text-purple-400';
      default: return 'from-gray-500/20 to-slate-500/20 border-gray-500/30 text-gray-400';
    }
  };

  return (
    <div className={`glass-card p-6 border-l-4 ${type === 'income' ? 'border-l-emerald-500' : type === 'expense' ? 'border-l-rose-500' : type === 'savings' ? 'border-l-purple-500' : 'border-l-gray-500'}`}>
      <div className="flex justify-between items-start">
        <div>
          <p className="text-sm font-medium text-gray-400 mb-1">{title}</p>
          <h3 className="text-3xl font-bold text-white tracking-tight">
            ₹{amount?.toLocaleString('en-IN') || '0'}
          </h3>
          {trend !== null && (
            <p className={`text-xs mt-2 flex items-center gap-1 ${trend >= 0 ? 'text-emerald-400' : 'text-rose-400'}`}>
              {trend >= 0 ? '↗' : '↘'} {Math.abs(trend)}% from last month
            </p>
          )}
        </div>
        <div className={`w-12 h-12 rounded-xl flex items-center justify-center text-2xl bg-gradient-to-br ${getGradient()}`}>
          {icon}
        </div>
      </div>
    </div>
  );
};

export default StatsCard;
