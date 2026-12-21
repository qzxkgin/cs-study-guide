import { useEffect, useMemo, useRef, useState } from 'react'
import { Card, Empty, Spin } from 'antd'
import * as echarts from 'echarts'
import { fetchGraph } from '../api/client'
import type { GraphData } from '../types'

const CATEGORY_COLOR: Record<string, string> = {
  专业核心: '#1677ff',
  专业选修: '#52c41a',
  通识必修: '#faad14',
  学科基础: '#722ed1',
  综合实践: '#eb2f96',
}

const COL_WIDTH = 300
const ROW_HEIGHT = 100
const PAD_X = 90
const PAD_Y = 70

interface Layout {
  positions: Map<number, { x: number; y: number }>
  width: number
  height: number
}

function buildLayout(data: GraphData): Layout {
  const byTerm = new Map<number, typeof data.nodes>()
  data.nodes.forEach((node) => {
    const list = byTerm.get(node.term) ?? []
    list.push(node)
    byTerm.set(node.term, list)
  })
  const terms = Array.from(byTerm.keys()).sort((a, b) => a - b)
  const positions = new Map<number, { x: number; y: number }>()
  let maxPerTerm = 0
  terms.forEach((term, col) => {
    const list = byTerm.get(term) ?? []
    maxPerTerm = Math.max(maxPerTerm, list.length)
    list.forEach((node, row) => {
      positions.set(node.id, {
        x: PAD_X + col * COL_WIDTH,
        y: PAD_Y + row * ROW_HEIGHT,
      })
    })
  })
  return {
    positions,
    width: PAD_X * 2 + (terms.length - 1) * COL_WIDTH + 140,
    height: PAD_Y * 2 + Math.max(1, maxPerTerm - 1) * ROW_HEIGHT,
  }
}

export default function GraphPage() {
  const containerRef = useRef<HTMLDivElement>(null)
  const [data, setData] = useState<GraphData | null>(null)
  const [loading, setLoading] = useState(true)

  const layout = useMemo(() => (data && data.nodes.length > 0 ? buildLayout(data) : null), [data])

  useEffect(() => {
    fetchGraph()
      .then((value) => setData(value))
      .finally(() => setLoading(false))
  }, [])

  useEffect(() => {
    if (!data || !layout || !containerRef.current) return

    const chart = echarts.init(containerRef.current)
    chart.setOption({
      tooltip: {
        formatter: (params: { data: { name: string; value: number; category: string } }) =>
          `${params.data.name}<br/>建议学期：第 ${params.data.value} 学期<br/>类别：${params.data.category}`,
      },
      series: [
        {
          type: 'graph',
          layout: 'none',
          roam: false,
          draggable: true,
          zoom: 1,
          center: [layout.width / 2, layout.height / 2],
          symbolSize: 28,
          label: {
            show: true,
            position: 'right',
            distance: 8,
            fontSize: 11,
            lineHeight: 15,
            backgroundColor: 'rgba(255,255,255,0.9)',
            padding: [2, 4],
            borderRadius: 3,
            formatter: (params: { name: string }) => params.name,
          },
          edgeSymbol: ['none', 'arrow'],
          edgeSymbolSize: 8,
          data: data.nodes.map((node) => ({
            id: String(node.id),
            name: `${node.code}\n${node.name}`,
            value: node.term,
            category: node.category,
            x: layout.positions.get(node.id)?.x ?? 0,
            y: layout.positions.get(node.id)?.y ?? 0,
            itemStyle: { color: CATEGORY_COLOR[node.category] ?? '#8c8c8c' },
          })),
          links: data.edges.map((edge) => ({
            source: String(edge.source),
            target: String(edge.target),
          })),
          lineStyle: { color: '#bfbfbf', curveness: 0.12, width: 1.3 },
        },
      ],
    })
    const resize = () => chart.resize()
    window.addEventListener('resize', resize)
    return () => {
      window.removeEventListener('resize', resize)
      chart.dispose()
    }
  }, [data, layout])

  return (
    <Card
      title="课程先修关系"
      extra={<span>按培养方案学期从左到右分列，箭头由先修课指向后续课，可横向滚动查看</span>}
    >
      {loading ? (
        <Spin />
      ) : data && layout ? (
        <div style={{ overflow: 'auto', maxHeight: '78vh', border: '1px solid #f0f0f0' }}>
          <div ref={containerRef} style={{ width: layout.width, height: layout.height }} />
        </div>
      ) : (
        <Empty description="暂无课程数据" />
      )}
    </Card>
  )
}
