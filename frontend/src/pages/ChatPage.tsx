import { useState } from 'react'
import { Alert, Button, Card, Space, Typography } from 'antd'
import { chat } from '../api/client'

interface Message {
  role: 'user' | 'assistant'
  content: string
}

const SYSTEM_PROMPT =
  '你是计算机专业的学习规划助手。只根据学生已提供的课程与档案信息给出建议，不要编造不存在的课程或政策。回答用简体中文，先给结论再解释理由。'

export default function ChatPage() {
  const [messages, setMessages] = useState<Message[]>([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [configured, setConfigured] = useState<boolean | null>(null)

  const send = async () => {
    const text = input.trim()
    if (!text || loading) return
    const next: Message[] = [...messages, { role: 'user', content: text }]
    setMessages(next)
    setInput('')
    setLoading(true)
    try {
      const result = await chat([
        { role: 'system', content: SYSTEM_PROMPT },
        ...next.map((m) => ({ role: m.role, content: m.content })),
      ])
      setConfigured(result.configured)
      setMessages([...next, { role: 'assistant', content: result.reply }])
    } catch (err) {
      setMessages([...next, { role: 'assistant', content: `请求失败：${(err as Error).message}` }])
    } finally {
      setLoading(false)
    }
  }

  return (
    <Card title="智能问答">
      <Space direction="vertical" style={{ width: '100%' }} size="middle">
        {configured === false && (
          <Alert
            type="warning"
            showIcon
            message="尚未配置大模型，问答不可用"
            description="在 backend/.env 设置 LLM_BASE_URL、LLM_API_KEY、LLM_MODEL 后重启后端即可启用；学期计划仍可正常使用。"
          />
        )}
        <div
          style={{
            minHeight: 320,
            maxHeight: '60vh',
            overflowY: 'auto',
            border: '1px solid #f0f0f0',
            borderRadius: 8,
            padding: 16,
          }}
        >
          {messages.length === 0 && (
            <Typography.Text type="secondary">
              可以直接提问，例如：我是大二想保研，下学期应该优先修哪几门课？
            </Typography.Text>
          )}
          {messages.map((m, idx) => (
            <div
              key={idx}
              style={{
                display: 'flex',
                justifyContent: m.role === 'user' ? 'flex-end' : 'flex-start',
                marginBottom: 12,
              }}
            >
              <div
                style={{
                  maxWidth: '76%',
                  padding: '8px 12px',
                  borderRadius: 8,
                  background: m.role === 'user' ? '#1677ff' : '#f5f5f5',
                  color: m.role === 'user' ? '#fff' : 'inherit',
                  whiteSpace: 'pre-wrap',
                }}
              >
                {m.content}
              </div>
            </div>
          ))}
        </div>
        <Space.Compact style={{ width: '100%' }}>
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault()
                void send()
              }
            }}
            placeholder="输入问题，回车发送，Shift+回车换行"
            rows={2}
            style={{ flex: 1, padding: 8, borderRadius: 6, border: '1px solid #d9d9d9', resize: 'none' }}
          />
          <Button type="primary" loading={loading} onClick={() => void send()}>
            发送
          </Button>
        </Space.Compact>
      </Space>
    </Card>
  )
}
