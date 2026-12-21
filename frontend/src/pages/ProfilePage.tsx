import { useEffect, useState } from 'react'
import { Button, Card, Col, Form, Input, InputNumber, Row, Select, message } from 'antd'
import { fetchCourses } from '../api/client'
import type { Course, Profile } from '../types'

interface Props {
  profile: Profile
  onSave: (profile: Profile) => void
}

export default function ProfilePage({ profile, onSave }: Props) {
  const [courses, setCourses] = useState<Course[]>([])
  const [form] = Form.useForm<Profile>()

  useEffect(() => {
    fetchCourses()
      .then((data) => setCourses(data))
      .catch((err: Error) => message.error(`课程加载失败：${err.message}`))
  }, [])

  const handleFinish = (values: Profile) => {
    onSave(values)
    message.success('档案已保存')
  }

  return (
    <Card title="我的档案">
      <Form form={form} layout="vertical" initialValues={profile} onFinish={handleFinish}>
        <Row gutter={16}>
          <Col span={8}>
            <Form.Item label="年级" name="grade">
              <Select
                options={['大一', '大二', '大三', '大四'].map((v) => ({ label: v, value: v }))}
              />
            </Form.Item>
          </Col>
          <Col span={8}>
            <Form.Item label="专业" name="major">
              <Input />
            </Form.Item>
          </Col>
          <Col span={8}>
            <Form.Item label="发展方向" name="target">
              <Select
                options={[
                  { label: '保研', value: '保研' },
                  { label: 'AI 方向深造', value: 'AI' },
                  { label: '就业', value: '就业' },
                ]}
              />
            </Form.Item>
          </Col>
          <Col span={8}>
            <Form.Item label="每周可投入学时" name="weekly_hours">
              <InputNumber min={1} max={60} style={{ width: '100%' }} />
            </Form.Item>
          </Col>
          <Col span={8}>
            <Form.Item label="本学期学分上限" name="max_credits">
              <InputNumber min={1} max={40} style={{ width: '100%' }} />
            </Form.Item>
          </Col>
          <Col span={24}>
            <Form.Item label="已完成课程" name="completed">
              <Select
                mode="multiple"
                showSearch
                optionFilterProp="label"
                placeholder="选择已经修完的课程"
                options={courses.map((c) => ({ label: `${c.code} ${c.name}`, value: c.id }))}
              />
            </Form.Item>
          </Col>
        </Row>
        <Button type="primary" htmlType="submit">
          保存档案
        </Button>
      </Form>
    </Card>
  )
}
