import React, { useState, useEffect } from 'react'
import { useAuthStore } from '../store/authStore'
import {
  LineChart,
  Line,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts'

function DashboardPage() {
  const { user } = useAuthStore()
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Simulate loading
    setLoading(false)
  }, [])

  // Demo data for metrics
  const metrics = {
    total_sources: 32,
    independent_sources: 14,
    primary_sources: 18,
    verified_sources: 24,
    total_claims: 86,
    verified_claims: 61,
    unverified_claims: 18,
    media_assets: 27,
    citation_coverage: 74,
    article_readiness: 68,
    compliance_score: 82,
  }

  // Chart data
  const sourceByTierData = [
    { name: 'Tier A', value: 8, fill: '#15803d' },
    { name: 'Tier B', value: 6, fill: '#16a34a' },
    { name: 'Tier C', value: 18, fill: '#86efac' },
  ]

  const claimVerificationData = [
    { name: 'Verified', value: 61, fill: '#15803d' },
    { name: 'Partially Verified', value: 12, fill: '#fbbf24' },
    { name: 'Unverified', value: 13, fill: '#ef4444' },
  ]

  const progressData = [
    { stage: 'Research', completed: 95, total: 100 },
    { stage: 'Verification', completed: 71, total: 100 },
    { stage: 'Citation', completed: 74, total: 100 },
    { stage: 'Compliance', completed: 82, total: 100 },
    { stage: 'Review', completed: 40, total: 100 },
  ]

  const MetricCard = ({
    label,
    value,
    subtext,
    bgColor = 'bg-blue-50',
  }: {
    label: string
    value: string | number
    subtext?: string
    bgColor?: string
  }) => (
    <div className={`card ${bgColor}`}>
      <p className="text-slate-600 text-sm font-medium mb-2">{label}</p>
      <p className="text-4xl font-bold text-slate-900 mb-1">{value}</p>
      {subtext && <p className="text-xs text-slate-500">{subtext}</p>}
    </div>
  )

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
          <p className="text-slate-600">Loading dashboard...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex justify-between items-start">
        <div>
          <h1 className="text-4xl font-bold text-slate-900 mb-2">
            Welcome, {user?.full_name}
          </h1>
          <p className="text-slate-600">
            NSWF Wikipedia Documentation Progress: <span className="font-bold text-primary-600">{metrics.article_readiness}%</span>
          </p>
        </div>
      </div>

      {/* Key Metrics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <MetricCard
          label="Sources"
          value={metrics.total_sources}
          subtext={`${metrics.independent_sources} Independent`}
          bgColor="bg-blue-50"
        />
        <MetricCard
          label="Verified Sources"
          value={metrics.verified_sources}
          subtext={`${Math.round((metrics.verified_sources / metrics.total_sources) * 100)}% of total`}
          bgColor="bg-green-50"
        />
        <MetricCard
          label="Claims"
          value={metrics.total_claims}
          subtext={`${metrics.verified_claims} Verified`}
          bgColor="bg-amber-50"
        />
        <MetricCard
          label="Media Assets"
          value={metrics.media_assets}
          subtext="Photos & Documents"
          bgColor="bg-purple-50"
        />
      </div>

      {/* Secondary Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <MetricCard
          label="Citations"
          value={`${metrics.citation_coverage}%`}
          subtext="Coverage"
          bgColor="bg-indigo-50"
        />
        <MetricCard
          label="Compliance"
          value={`${metrics.compliance_score}%`}
          subtext="Wikipedia Ready"
          bgColor="bg-rose-50"
        />
        <MetricCard
          label="Article Readiness"
          value={`${metrics.article_readiness}%`}
          subtext="Overall Progress"
          bgColor="bg-cyan-50"
        />
      </div>

      {/* Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Sources by Tier */}
        <div className="card">
          <h3 className="text-lg font-semibold text-slate-900 mb-4">
            Sources by Tier
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={sourceByTierData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value }) => `${name}: ${value}`}
                outerRadius={100}
                fill="#8884d8"
                dataKey="value"
              >
                {sourceByTierData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.fill} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Claim Verification Status */}
        <div className="card">
          <h3 className="text-lg font-semibold text-slate-900 mb-4">
            Claim Verification Status
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={claimVerificationData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, value }) => `${name}: ${value}`}
                outerRadius={100}
                fill="#8884d8"
                dataKey="value"
              >
                {claimVerificationData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.fill} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Research Progress */}
      <div className="card">
        <h3 className="text-lg font-semibold text-slate-900 mb-6">
          Research Workflow Progress
        </h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={progressData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="stage" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey="completed" fill="#15803d" name="Completed %" />
            <Bar dataKey="total" fill="#cbd5e1" name="Target %" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Next Steps */}
      <div className="card border-l-4 border-primary-600">
        <h3 className="text-lg font-semibold text-slate-900 mb-4">
          Next Steps
        </h3>
        <ul className="space-y-3">
          <li className="flex items-start">
            <span className="inline-flex items-center justify-center h-6 w-6 rounded-full bg-primary-100 text-primary-600 text-sm font-semibold mr-3">
              1
            </span>
            <span className="text-slate-700">
              Review and verify unverified claims (18 remaining)
            </span>
          </li>
          <li className="flex items-start">
            <span className="inline-flex items-center justify-center h-6 w-6 rounded-full bg-primary-100 text-primary-600 text-sm font-semibold mr-3">
              2
            </span>
            <span className="text-slate-700">
              Add missing citations for 12 claims
            </span>
          </li>
          <li className="flex items-start">
            <span className="inline-flex items-center justify-center h-6 w-6 rounded-full bg-primary-100 text-primary-600 text-sm font-semibold mr-3">
              3
            </span>
            <span className="text-slate-700">
              Verify copyright status for 8 media assets
            </span>
          </li>
          <li className="flex items-start">
            <span className="inline-flex items-center justify-center h-6 w-6 rounded-full bg-primary-100 text-primary-600 text-sm font-semibold mr-3">
              4
            </span>
            <span className="text-slate-700">
              Run final Wikipedia compliance check
            </span>
          </li>
        </ul>
      </div>

      {/* Demo Data Notice */}
      <div className="card border border-amber-200 bg-amber-50">
        <div className="flex items-start gap-3">
          <div className="text-2xl">⚠️</div>
          <div>
            <h4 className="font-semibold text-amber-900 mb-1">Demo Data</h4>
            <p className="text-sm text-amber-800">
              This dashboard displays sample data for demonstration purposes. All
              demo facts require verification before inclusion in the final Wikipedia
              draft. Real data will be populated as you add sources, claims, and
              conduct research.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default DashboardPage
