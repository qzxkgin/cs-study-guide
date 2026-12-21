import { useState } from 'react'
import { Alert, Button, Card, Select, Space, Table, Tag, message } from 'antd'
import { buildPlan } from '../api/client'
import type { PlanItem, PlanResponse, Profile } from '../types'

interface Props {
  profile: Profile
}

const TERMS = Array.from({ length: 8 }, (_, i) => i + 1)
const termLabel = (v: number) => `第 ${v} 学期（${Math.ceil(v / 2)}-${v % 2 === 1 ? 1 : 2}）`

const columns = [
  {
    title: '课程',
    dataIndex: ['course', 'name'],
    render: (_: unknown, row: PlanItem) => (
      <Space>
        <Tag color="blue">{row.course.code}</Tag>
        {row.course.name}
      </Space>
    ),
  },
  { title: '学分', dataIndex: ['course', 'credits'], width: 80 },
  { title: '建议学期', dataIndex: ['course', 'term'], width: 100 },
  { title: '类别', dataIndex: ['course', 'category'], width: 110 },
  { title: '难度', dataIndex: ['course', 'difficulty'], width: 80 },
  { title: '匹配分', dataIndex: 'score', width: 90 },
  { title: '推荐理由', dataIndex: 'reason' },
]

export default function PlanPage({ profile }: Props) {
  const [term, setTerm] = useState(1)
  const [result, setResult] = useState<PlanResponse | null>(null)
  const [loading, setLoading] = useState(false)

  const handleBuild = async () => {
    setLoading(true)
    try {
      setResult(await buildPlan(profile, term))
    } catch (err) {
      message.error(`生成失败：${(err as Error).message}`)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Card
      title="学期学习计划"
      extra={
        <Space>
          <span>目标学期</span>
          <Select
            value={term}
            style={{ width: 100 }}
            onChange={setTerm}
            options={TERMS.map((v) => ({ label: termLabel(v), value: v }))}
          />
          <Button type="primary" loading={loading} onClick={handleBuild}>
            生成计划
          </Button>
        </Space>
      }
    >
      {result && (
        <Space direction="vertical" style={{ width: '100%' }} size="middle">
          {profile.completed.length === 0 && (
            <Alert
              type="info"
              showIcon
              message="尚未勾选已修课程：系统会优先推荐低年级补修课。若某些课已经修过，请先到「我的档案」中勾选。"
            />
          )}
          <Alert
            type="info"
            showIcon
            message={`共推荐 ${result.items.length} 门课，合计 ${result.total_credits} 学分`}
          />
          {result.warnings.map((w) => (
            <Alert key={w} type="warning" showIcon message={w} />
          ))}
        </Space>
      )}
      <Table<PlanItem>
        style={{ marginTop: 16 }}
        rowKey={(row) => row.course.id}
        columns={columns}
        dataSource={result?.items ?? []}
        pagination={false}
      />
    </Card>
  )
}
