<script setup>
import { ref, onMounted } from 'vue'
import DeviceAuthPanel from './components/DeviceAuthPanel.vue'
import PassSetupPanel from './components/PassSetupPanel.vue'
import { GH, getToken, getUsername, clearSession, fetchUser } from './github.js'

const showAuth = ref(false)
const showPass = ref(false)

const sections = [
  {
    title: '🤖 学习中心（主力）', cards: [
      { icon: '💰', name: '金融测评 · 合体版', desc: '114 题 8 章 · 60 分钟考试断点续考 · 错题遗忘曲线 · 12 篇深度讲解', tag: '主力', href: 'agent-finance.html', hot: true },
      { icon: '🇪🇸', name: '西语 A2 · 合体版', desc: '272 词 · 20 语法卡 · 114 动词变位与练习 · 句子训练/每日一句 · 遗忘曲线', tag: '主力', href: 'agent-spanish.html', hot: true },
      { icon: '🛰️', name: '账号与同步中心', desc: '登录/接力/密码 · 全站数据云同步 · 旧版数据一键迁移', tag: '账号', href: 'study.html' },
      { icon: '📘', name: '现代西班牙语 · 课程', desc: '教材五板块交互化 · 课文精读/词汇/语法变位/课后练习 · 已完成 1-3 课', tag: '新 · 逐课扩展', href: 'xiandai.html', hot: true }
    ]
  },
  {
    title: '🗺️ Travel Maps', cards: [
      { icon: '🇨🇳', name: '中国足迹 · 地级市', desc: '360+ 地级行政区打卡', tag: '地图', href: '中国旅行足迹地图.html' },
      { icon: '🗺️', name: '中国足迹 · 县级', desc: '2,800+ 县级行政区打卡', tag: '地图', href: '中国旅行足迹-县级.html' },
      { icon: '🚇', name: '北京地铁打卡', desc: '27 条线路 · 410 站点', tag: '地图', href: '北京地铁打卡地图.html' }
    ]
  },
  {
    title: '📱 Mobile', cards: [
      { icon: '🇨🇳', name: '中国足迹 · iPhone', desc: '地级市触屏优化版', tag: '移动端', href: '中国旅行足迹-iPhone.html' },
      { icon: '🚇', name: '北京地铁 · iPhone', desc: '地铁触屏优化版', tag: '移动端', href: '北京地铁打卡-iPhone.html' }
    ]
  }
]

const cloud = ref('checking')
const username = ref('')

async function check() {
  username.value = getUsername()
  if (!GH.configured) { cloud.value = 'notconfig'; return }
  if (!getToken()) { cloud.value = 'off'; return }
  try {
    const u = await fetchUser(getToken())
    username.value = u.login
    cloud.value = 'on'
  } catch (e) {
    cloud.value = 'off'
    username.value = ''
  }
}
onMounted(check)

function onAuthClose() {
  showAuth.value = false
  check()
}

function logout() {
  clearSession()
  username.value = ''
  cloud.value = 'off'
}
</script>

<template>
  <div>
    <div class="header">
      <div class="avatar">🌏</div>
      <h1>My Space</h1>
      <p>探索 · 记录 · 学习</p>
    </div>

    <div v-if="cloud === 'on'" class="cloudbar">
      ✅ 已登录 <b>{{ username }}</b> · 学习数据自动同步中 · <a href="study.html">进入学习中心 →</a>
      <a class="lgout" style="margin-left:10px" @click="showPass = true">🔒 同步密码</a>
      <span class="lgout" @click="logout">退出</span>
    </div>
    <div v-else-if="cloud === 'off'" class="cloudbar">
      ☁️ 全站统一登录：<a href="javascript:void(0)" @click="showAuth = true" style="font-weight:800">点此登录</a>（接力 / 密码 / 首次绑定三选一，登录一次全站通用）
      · 首次使用需一次性绑定
      <a href="https://github.com/settings/personal-access-tokens/new" target="_blank" rel="noopener">生成令牌→粘贴</a>，约 2 分钟；
      不登录也可单机使用；任何人也可用自己的 GitHub 账号开启自己的同步
    </div>
    <div v-else class="cloudbar">
      ☁️ 正在检查云同步状态…
    </div>

    <DeviceAuthPanel v-if="showAuth" @close="onAuthClose" />
    <PassSetupPanel v-if="showPass" @close="showPass = false" />

    <div v-for="sec in sections" :key="sec.title" class="section">
      <div class="section-title">{{ sec.title }}</div>
      <div class="cards">
        <a v-for="c in sec.cards" :key="c.name" class="pcard" :class="{ hot: c.hot }" :href="c.href">
          <span class="icon">{{ c.icon }}</span>
          <h3>{{ c.name }}</h3>
          <div class="desc">{{ c.desc }}</div>
          <span class="tag">{{ c.tag }}</span>
        </a>
      </div>
    </div>

    <div class="footer">
      <p>All data stored locally in your browser · No tracking · No uploads</p>
      <p class="vbadge">🤖 My Space · Vue 3 + GitHub 数据层（零服务器）· Agent 版</p>
    </div>
  </div>
</template>

<style scoped>
.header{padding:40px 0 30px;text-align:center}
.header .avatar{width:60px;height:60px;border-radius:50%;background:linear-gradient(135deg,var(--accent),var(--accent2));display:inline-flex;align-items:center;justify-content:center;font-size:26px;margin-bottom:18px;box-shadow:0 4px 14px rgba(29,78,137,.25)}
.header h1{font-family:var(--serif);font-size:30px;font-weight:900;letter-spacing:2px;color:var(--text)}
.header h1 em{font-style:normal;color:var(--accent)}
.header p{color:var(--text2);font-size:14px;margin-top:8px;letter-spacing:3px}
.cloudbar{border:1px solid var(--accent);background:var(--card);color:var(--accent);border-radius:12px;padding:12px 18px;font-size:13px;margin-bottom:28px;line-height:1.8}
.cloudbar.off{border-color:var(--border);background:var(--card2);color:var(--text2)}
.cloudbar code{background:rgba(29,78,137,.08);padding:1px 6px;border-radius:6px;font-size:12px}
.cloudbar a{color:var(--accent);font-weight:700}
.cloudbar .lgout{float:right;color:var(--text2);cursor:pointer;margin-left:12px}
.cloudbar .lgout:hover{color:var(--danger)}
.section{margin-bottom:38px}
.section-title{font-family:var(--serif);font-size:14px;font-weight:700;color:var(--text3);text-transform:uppercase;letter-spacing:3px;margin-bottom:16px;padding-left:4px;border-left:4px solid var(--accent);padding-left:14px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
@media(max-width:760px){.cards{grid-template-columns:repeat(2,1fr)}}
@media(max-width:480px){.cards{grid-template-columns:1fr}}
.pcard{position:relative;background:var(--card);border:1px solid var(--border);border-radius:14px;padding:22px;text-decoration:none;color:inherit;transition:all .3s cubic-bezier(.4,0,.2,1);overflow:hidden}
.pcard::after{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,transparent,var(--accent),transparent);opacity:0;transition:opacity .3s}
.pcard:hover{transform:translateY(-4px);border-color:var(--accent);box-shadow:0 10px 28px rgba(29,78,137,.12);background:#fff}
.pcard:hover::after{opacity:1}
.pcard .icon{font-size:34px;margin-bottom:12px;display:block}
.pcard h3{font-family:var(--serif);font-size:16.5px;font-weight:800;margin-bottom:6px;color:var(--text)}
.pcard .desc{font-size:12.5px;color:var(--text2);line-height:1.6}
.pcard .tag{display:inline-block;margin-top:12px;padding:3px 10px;border-radius:6px;font-size:10.5px;font-weight:600;letter-spacing:.5px;background:rgba(29,78,137,.08);color:var(--accent)}
.pcard.hot{border-color:var(--accent);background:linear-gradient(180deg,rgba(29,78,137,.05),var(--card))}
.pcard.hot::after{opacity:.6}
.footer{margin-top:44px;padding-top:24px;border-top:2px solid var(--border);text-align:center}
.footer p{font-size:11.5px;color:var(--text3);line-height:1.9}
.footer .vbadge{margin-top:6px;font-family:var(--serif);letter-spacing:2px}
</style>
