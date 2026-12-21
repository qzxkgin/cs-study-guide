import { useState } from 'react'
import { useLocation, useNavigate, Navigate, Route, Routes } from 'react-router-dom'
import { Layout, Menu, Typography } from 'antd'
import ProfilePage from './pages/ProfilePage'
import PlanPage from './pages/PlanPage'
import GraphPage from './pages/GraphPage'
import ChatPage from './pages/ChatPage'
import type { Profile } from './types'

const { Header, Content } = Layout

const DEFAULT_PROFILE: Profile = {
  grade: '大一',
  major: '计算机科学与技术',
  target: '保研',
  weekly_hours: 12,
  max_credits: 20,
  completed: [],
}

function loadProfile(): Profile {
  const raw = localStorage.getItem('cs-study-guide-profile')
  if (!raw) return DEFAULT_PROFILE
  try {
    return { ...DEFAULT_PROFILE, ...(JSON.parse(raw) as Partial<Profile>) }
  } catch {
    return DEFAULT_PROFILE
  }
}

const MENU_ITEMS = [
  { key: '/profile', label: '我的档案' },
  { key: '/plan', label: '学期计划' },
  { key: '/graph', label: '先修关系' },
  { key: '/chat', label: '智能问答' },
]

export default function App() {
  const [profile, setProfile] = useState<Profile>(loadProfile)
  const navigate = useNavigate()
  const location = useLocation()

  const saveProfile = (next: Profile) => {
    setProfile(next)
    localStorage.setItem('cs-study-guide-profile', JSON.stringify(next))
  }

  return (
    <Layout>
      <Header style={{ display: 'flex', alignItems: 'center', gap: 24 }}>
        <Typography.Text style={{ color: '#fff', fontSize: 18, fontWeight: 600 }}>
          计算机学习指导
        </Typography.Text>
        <Menu
          theme="dark"
          mode="horizontal"
          selectedKeys={[location.pathname]}
          items={MENU_ITEMS}
          onClick={({ key }) => navigate(key)}
          style={{ flex: 1, minWidth: 0 }}
        />
      </Header>
      <Content style={{ padding: 24 }}>
        <div className="page">
          <Routes>
            <Route path="/" element={<Navigate to="/profile" replace />} />
            <Route path="/profile" element={<ProfilePage profile={profile} onSave={saveProfile} />} />
            <Route path="/plan" element={<PlanPage profile={profile} />} />
            <Route path="/graph" element={<GraphPage />} />
            <Route path="/chat" element={<ChatPage />} />
          </Routes>
        </div>
      </Content>
    </Layout>
  )
}
