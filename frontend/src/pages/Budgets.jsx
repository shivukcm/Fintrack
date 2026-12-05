import React, { useState, useEffect } from 'react';
import client from '../api/client';

const Budgets = () => {
  const [budgets, setBudgets] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchBudgets = async () => {
      try {
        const today = new Date();
        const res = await client.get(`/budgets/?month=${today.getMonth() + 1}&year=${today.getFullYear()}`);
        setBudgets(res.data);
      } catch (error) {
        console.error('Failed to fetch budgets', error);
      } finally {
        setLoading(false);
      }
    };
    fetchBudgets();
  }, []);

  return (
    <div className="p-8 max-w-7xl mx-auto animate-in fade-in duration-500">
      <div className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Budgets</h1>
          <p className="text-gray-400">Track your spending limits for this month.</p>
        </div>
        <button className="btn-primary flex items-center gap-2">
          <span>+</span> Create Budget
        </button>
      </div>

      {loading ? (
        <div className="text-center text-gray-400 p-8">Loading budgets...</div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {budgets.map((budget) => {
            const percent = Math.min(100, Math.max(0, (budget.spent / budget.amount) * 100));
            const isOver = budget.spent > budget.amount;
            
            return (
              <div key={budget.id} className="glass-card p-6">
                <div className="flex justify-between items-center mb-4">
                  <div className="flex items-center gap-3">
                    <div className="w-10 h-10 rounded-full flex items-center justify-center text-xl" style={{ backgroundColor: `${budget.category_detail?.color}20`, color: budget.category_detail?.color }}>
                      {budget.category_detail?.icon}
                    </div>
                    <h3 className="text-lg font-bold text-white">{budget.category_detail?.name}</h3>
                  </div>
                  <div className="text-right">
                    <p className="text-sm text-gray-400 mb-1">Spent / Budget</p>
                    <p className="font-bold text-white">
                      ₹{budget.spent} <span className="text-gray-500 text-sm font-normal">/ ₹{budget.amount}</span>
                    </p>
                  </div>
                </div>

                <div className="w-full bg-navy-900/50 rounded-full h-3 mb-2 overflow-hidden border border-white/5">
                  <div 
                    className={`h-3 rounded-full ${isOver ? 'bg-red-500' : 'bg-purple-500'}`}
                    style={{ width: `${percent}%` }}
                  ></div>
                </div>
                <p className={`text-xs text-right ${isOver ? 'text-red-400 font-medium' : 'text-gray-400'}`}>
                  {isOver ? `Over budget by ₹${budget.spent - budget.amount}` : `${100 - Math.round(percent)}% remaining`}
                </p>
              </div>
            );
          })}
          {budgets.length === 0 && (
            <div className="col-span-full text-center text-gray-400 p-8 glass-card">
              No budgets found for this month.
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default Budgets;
