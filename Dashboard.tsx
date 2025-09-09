import React from 'react';

interface DashboardProps {
  // Add props as needed
}

const Dashboard: React.FC<DashboardProps> = () => {
  return (
    <div className="dashboard-container">
      <div className="dashboard-header">
        <h1>Quotation Dashboard</h1>
        <p>Overview of all quotation activities and performance metrics</p>
      </div>

      {/* Key Metrics */}
      <div className="metrics-grid">
        <div className="metric-card">
          <h3>Total Quotes</h3>
          <div className="metric-value">24</div>
          <div className="metric-change positive">+12% from last month</div>
        </div>
        <div className="metric-card">
          <h3>Approval Rate</h3>
          <div className="metric-value">75%</div>
          <div className="metric-change positive">+5% from last month</div>
        </div>
        <div className="metric-card">
          <h3>Average Quote Value</h3>
          <div className="metric-value">$85,250</div>
          <div className="metric-change positive">+8% from last month</div>
        </div>
        <div className="metric-card">
          <h3>Pending Quotes</h3>
          <div className="metric-value">4</div>
          <div className="metric-change negative">-2 from last week</div>
        </div>
      </div>

      {/* Recent Activity */}
      <div className="recent-activity">
        <h2>Recent Quote Activity</h2>
        <div className="activity-list">
          <div className="activity-item">
            <div className="activity-icon approved">✓</div>
            <div className="activity-content">
              <div className="activity-title">Quote Q-2024-001 approved by ABC Corp</div>
              <div className="activity-time">2 hours ago</div>
            </div>
            <div className="activity-amount">$125,000</div>
          </div>
          <div className="activity-item">
            <div className="activity-icon pending">⏳</div>
            <div className="activity-content">
              <div className="activity-title">New quote Q-2024-004 created for XYZ Ltd</div>
              <div className="activity-time">4 hours ago</div>
            </div>
            <div className="activity-amount">$95,500</div>
          </div>
          <div className="activity-item">
            <div className="activity-icon rejected">✗</div>
            <div className="activity-content">
              <div className="activity-title">Quote Q-2024-003 rejected by DEF Inc</div>
              <div className="activity-time">1 day ago</div>
            </div>
            <div className="activity-amount">$45,200</div>
          </div>
        </div>
      </div>

      {/* Quick Actions */}
      <div className="quick-actions">
        <h2>Quick Actions</h2>
        <div className="action-buttons">
          <button className="action-btn primary">Create New Quote</button>
          <button className="action-btn secondary">View All Quotes</button>
          <button className="action-btn tertiary">Generate Report</button>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;