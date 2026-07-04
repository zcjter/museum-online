<template>
  <div v-if="museum">
    <div class="detail-header">
      <div class="detail-header-bg"></div>
      <div class="header-actions">
        <el-button v-if="currentUser && !isAdmin" type="success" @click="openAppointmentUserDialog">
          <el-icon><Calendar /></el-icon> 预约参观
        </el-button>
        <el-button v-if="currentUser && !isAdmin" type="info" @click="showMyAppointments">
          <el-icon><Bell /></el-icon> 我的预约
          <el-badge v-if="pendingCount > 0" :value="pendingCount" class="badge" />
        </el-button>
        <el-button v-if="!currentUser" type="primary" size="small" @click="goToLogin">登录</el-button>
        <el-dropdown v-else trigger="click">
          <el-button type="primary" size="small">
            {{ currentUser.nickname || currentUser.username }}
            <el-icon><ArrowDown /></el-icon>
          </el-button>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item @click="logout">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
      <el-button class="back-btn" type="primary" :icon="Back" circle @click="goBack" />
      <div class="detail-header-overlay">
        <h1>{{ museum.name }}</h1>
        <div class="detail-info">
          <span v-if="museum.location">
            <el-icon><Location /></el-icon>
            {{ museum.location }}
          </span>
          <span v-if="museum.openingHours">
            <el-icon><Clock /></el-icon>
            {{ museum.openingHours }}
          </span>
          <span v-if="museum.contactPhone">
            <el-icon><Phone /></el-icon>
            {{ museum.contactPhone }}
          </span>
        </div>
      </div>
    </div>

    <div class="detail-content">
      <el-tabs v-model="activeTab" class="detail-tabs">
        <el-tab-pane label="简介" name="intro">
          <div v-if="museum.description" class="md-content" v-html="renderMarkdown(museum.description)"></div>
          <div v-else class="empty-state">
            <el-icon :size="80"><Document /></el-icon>
            <p>暂无介绍</p>
          </div>
        </el-tab-pane>

        <el-tab-pane label="资讯动态" name="news">
          <div style="margin-bottom: 20px;">
            <el-button v-if="isAdmin" type="primary" @click="openNewsDialog()">
              <el-icon><Plus /></el-icon> 添加资讯
            </el-button>
            <el-button v-if="isAdmin" type="success" @click="showAppointmentDialog">
              <el-icon><Calendar /></el-icon> 查看预约
            </el-button>
          </div>
          <div class="news-list">
            <div v-for="news in newsList" :key="news.id" class="news-item">
              <div class="news-header">
                <span class="news-category">{{ getCategoryName(news.category) }}</span>
                <h4>{{ news.title }}</h4>
              </div>
              <p class="news-content">{{ news.content?.substring(0, 150) }}...</p>
              <div class="news-footer">
                <span>{{ formatDate(news.createTime) }}</span>
                <el-button v-if="isAdmin" size="small" type="danger" @click="deleteNews(news.id)">删除</el-button>
              </div>
            </div>
          </div>
          <div v-if="newsList.length === 0" class="empty-state">
            <el-icon :size="80"><Document /></el-icon>
            <p>暂无资讯</p>
          </div>
        </el-tab-pane>

        <el-tab-pane label="观众评分" name="ratings">
          <div v-if="currentUser && currentUser.id && !isAdmin" class="rating-form">
            <el-rate v-model="newRating" :max="5" />
            <el-input v-model="ratingComment" type="textarea" :rows="2" placeholder="写下你的评价..." style="margin-top: 10px;" />
            <el-button type="primary" @click="submitRating" style="margin-top: 10px;">提交评分</el-button>
          </div>
          <div v-else-if="isAdmin" class="rating-form" style="text-align: center;">
            <p>管理员无法参与评分</p>
          </div>
          <div v-else class="rating-form" style="text-align: center;">
            <p>登录后可参与评分</p>
            <el-button type="primary" @click="goToLogin">登录</el-button>
          </div>
          <div class="rating-list">
            <div v-for="rating in ratings" :key="rating.id" class="rating-item">
              <div class="rating-header">
                <span class="rating-user">{{ rating.username || '游客' }}</span>
                <el-rate :value="rating.rating" :max="5" disabled size="small" />
              </div>
              <p class="rating-comment">{{ rating.comment }}</p>
              <span class="rating-time">{{ formatDate(rating.createTime) }}</span>
            </div>
          </div>
          <div v-if="ratings.length === 0" class="empty-state">
            <el-icon :size="80"><Star /></el-icon>
            <p>暂无评分，快来评价吧！</p>
          </div>
        </el-tab-pane>

        <el-tab-pane label="馆藏文物" name="artifacts">
          <div style="margin-bottom: 20px;">
            <el-button v-if="isAdmin" type="primary" @click="openArtifactDialog()">
              <el-icon><Plus /></el-icon> 添加文物
            </el-button>
          </div>
          <div class="artifact-grid">
            <div v-for="artifact in artifacts" :key="artifact.id" class="artifact-card">
              <div class="artifact-image" @click="goToArtifactDetail(artifact.id)">
                <img v-if="artifact.imageUrl" :src="artifact.imageUrl" alt="">
                <el-icon v-else :size="50" style="color: #999;"><Box /></el-icon>
              </div>
              <div class="artifact-info">
                <h4 class="artifact-name" @click="goToArtifactDetail(artifact.id)">{{ artifact.name }}</h4>
                <div class="artifact-era">{{ artifact.era || '年代未知' }}</div>
                <div style="margin-top: 10px; display: flex; gap: 8px;">
                  <el-button v-if="isAdmin" size="small" type="warning" @click.stop="openArtifactDialog(artifact)">编辑</el-button>
                  <el-button v-if="isAdmin" size="small" type="danger" @click.stop="deleteArtifact(artifact.id)">删除</el-button>
                </div>
              </div>
            </div>
          </div>
          <div v-if="artifacts.length === 0" class="empty-state">
            <el-icon :size="80"><Box /></el-icon>
            <p>暂无馆藏文物</p>
          </div>
        </el-tab-pane>

        <el-tab-pane label="活动安排" name="activities">
          <div style="margin-bottom: 20px;">
            <el-button v-if="isAdmin" type="primary" @click="openActivityDialog()">
              <el-icon><Plus /></el-icon> 添加活动
            </el-button>
          </div>
          <div class="activity-timeline">
            <div v-for="activity in activities" :key="activity.id" class="activity-item">
              <h4 class="activity-title">{{ activity.title }}</h4>
              <div class="activity-time">
                <el-icon><Calendar /></el-icon>
                {{ formatDate(activity.startTime) }} - {{ formatDate(activity.endTime) }}
              </div>
              <div v-if="activity.content" class="md-content" v-html="renderMarkdown(activity.content)"></div>
              <div style="margin-top: 10px;">
                <el-button v-if="isAdmin" size="small" type="warning" @click="openActivityDialog(activity)">编辑</el-button>
                <el-button v-if="isAdmin" size="small" type="danger" @click="deleteActivity(activity.id)">删除</el-button>
              </div>
            </div>
          </div>
          <div v-if="activities.length === 0" class="empty-state">
            <el-icon :size="80"><Calendar /></el-icon>
            <p>暂无活动安排</p>
          </div>
        </el-tab-pane>
      </el-tabs>
    </div>

    <el-dialog v-model="artifactDialogVisible" :title="artifactDialogTitle" width="600px">
      <el-form :model="artifactForm" label-width="100px">
        <el-form-item label="文物名称">
          <el-input v-model="artifactForm.name" placeholder="请输入文物名称" />
        </el-form-item>
        <el-form-item label="所属年代">
          <el-input v-model="artifactForm.era" placeholder="如：宋代、明代" />
        </el-form-item>
        <el-form-item label="图片">
          <el-upload
            class="avatar-uploader"
            action="/api/upload"
            :show-file-list="false"
            :on-success="(response) => handleUploadSuccess(response, 'artifact')"
            :on-error="handleUploadError"
            :before-upload="beforeUpload"
          >
            <img v-if="artifactForm.imageUrl" :src="artifactForm.imageUrl" class="avatar" />
            <el-icon v-else class="avatar-uploader-icon"><Plus /></el-icon>
          </el-upload>
          <div v-if="artifactForm.imageUrl" style="margin-top: 10px;">
            <el-button size="small" type="danger" text @click="artifactForm.imageUrl = ''">删除图片</el-button>
          </div>
        </el-form-item>
        <el-form-item label="文物介绍">
          <el-input v-model="artifactForm.description" type="textarea" :rows="8" placeholder="使用Markdown格式编写..." />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="artifactDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveArtifact">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="activityDialogVisible" :title="activityDialogTitle" width="600px">
      <el-form :model="activityForm" label-width="100px">
        <el-form-item label="活动标题">
          <el-input v-model="activityForm.title" placeholder="请输入活动标题" />
        </el-form-item>
        <el-form-item label="开始日期">
          <el-date-picker v-model="activityForm.startTime" type="date" value-format="YYYY-MM-DD" placeholder="选择开始日期" style="width: 100%" />
        </el-form-item>
        <el-form-item label="结束日期">
          <el-date-picker v-model="activityForm.endTime" type="date" value-format="YYYY-MM-DD" placeholder="选择结束日期" style="width: 100%" />
        </el-form-item>
        <el-form-item label="图片">
          <el-upload
            class="avatar-uploader"
            action="/api/upload"
            :show-file-list="false"
            :on-success="(response) => handleUploadSuccess(response, 'activity')"
            :on-error="handleUploadError"
            :before-upload="beforeUpload"
          >
            <img v-if="activityForm.imageUrl" :src="activityForm.imageUrl" class="avatar" />
            <el-icon v-else class="avatar-uploader-icon"><Plus /></el-icon>
          </el-upload>
          <div v-if="activityForm.imageUrl" style="margin-top: 10px;">
            <el-button size="small" type="danger" text @click="activityForm.imageUrl = ''">删除图片</el-button>
          </div>
        </el-form-item>
        <el-form-item label="活动内容">
          <el-input v-model="activityForm.content" type="textarea" :rows="8" placeholder="使用Markdown格式编写..." />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="activityDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveActivity">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="newsDialogVisible" :title="activityDialogTitle" width="600px">
      <el-form :model="newsForm" label-width="100px">
        <el-form-item label="资讯标题">
          <el-input v-model="newsForm.title" placeholder="请输入资讯标题" />
        </el-form-item>
        <el-form-item label="分类">
          <el-select v-model="newsForm.category" placeholder="请选择">
            <el-option label="资讯" value="NEWS" />
            <el-option label="公告" value="NOTICE" />
            <el-option label="活动" value="EVENT" />
          </el-select>
        </el-form-item>
        <el-form-item label="内容">
          <el-input v-model="newsForm.content" type="textarea" :rows="8" placeholder="请输入内容" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="newsDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveNews">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="appointmentUserDialogVisible" title="预约参观" width="500px">
      <el-form :model="userAppointmentForm" label-width="100px">
        <el-form-item label="参观人姓名">
          <el-input v-model="userAppointmentForm.visitorName" placeholder="请输入姓名" />
        </el-form-item>
        <el-form-item label="联系电话">
          <el-input v-model="userAppointmentForm.visitorPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="参观人数">
          <el-input-number v-model="userAppointmentForm.visitorCount" :min="1" :max="50" />
        </el-form-item>
        <el-form-item label="参观日期">
          <el-date-picker v-model="userAppointmentForm.visitDate" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" style="width: 100%" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="userAppointmentForm.remark" type="textarea" :rows="2" placeholder="其他说明" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="appointmentUserDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitUserAppointment">提交预约</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="appointmentDialogVisible" title="预约管理" width="800px">
      <el-table :data="appointments" stripe>
        <el-table-column prop="visitorName" label="参观人" />
        <el-table-column prop="visitorPhone" label="联系电话" />
        <el-table-column prop="visitorCount" label="人数" width="80" />
        <el-table-column prop="visitDate" label="参观日期" />
        <el-table-column prop="username" label="预约人" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag v-if="row.status === 'PENDING'" type="warning">待审核</el-tag>
            <el-tag v-else-if="row.status === 'APPROVED'" type="success">已通过</el-tag>
            <el-tag v-else-if="row.status === 'REJECTED'" type="danger">已拒绝</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180">
          <template #default="{ row }">
            <el-button v-if="row.status === 'PENDING'" size="small" type="success" @click="reviewAppointment(row, 'APPROVED')">通过</el-button>
            <el-button v-if="row.status === 'PENDING'" size="small" type="danger" @click="reviewAppointment(row, 'REJECTED')">拒绝</el-button>
            <span v-else>
              审核人: {{ row.reviewerName }}<br/>
              {{ row.reviewRemark }}
            </span>
          </template>
        </el-table-column>
      </el-table>
      <template #footer>
        <el-button @click="appointmentDialogVisible = false">关闭</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="myAppointmentDialogVisible" title="我的预约" width="600px">
      <el-table :data="myAppointments" stripe>
        <el-table-column prop="visitorName" label="参观人" />
        <el-table-column prop="visitorCount" label="人数" width="80" />
        <el-table-column prop="visitDate" label="参观日期" />
        <el-table-column prop="remark" label="备注" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag v-if="row.status === 'PENDING'" type="warning">待审核</el-tag>
            <el-tag v-else-if="row.status === 'APPROVED'" type="success">已通过</el-tag>
            <el-tag v-else-if="row.status === 'REJECTED'" type="danger">已拒绝</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="审核信息">
          <template #default="{ row }">
            <span v-if="row.reviewerName">
              审核人: {{ row.reviewerName }}<br/>
              {{ row.reviewRemark }}
            </span>
          </template>
        </el-table-column>
      </el-table>
      <template #footer>
        <el-button @click="myAppointmentDialogVisible = false">关闭</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Location, Clock, Phone, Document, Box, Calendar, Plus, Back, ArrowDown, Star, Bell } from '@element-plus/icons-vue'
import { museumApi, artifactApi, activityApi, newsApi, ratingApi, appointmentApi } from '../api'

const route = useRoute()
const router = useRouter()
const museum = ref(null)
const artifacts = ref([])
const activities = ref([])
const activeTab = ref('intro')
const currentUser = ref(null)
const isAdmin = ref(false)
const artifactDialogVisible = ref(false)
const activityDialogVisible = ref(false)
const newsDialogVisible = ref(false)
const appointmentDialogVisible = ref(false)
const appointmentUserDialogVisible = ref(false)
const myAppointmentDialogVisible = ref(false)
const newsList = ref([])
const ratings = ref([])
const appointments = ref([])
const myAppointments = ref([])
const pendingCount = ref(0)
const newRating = ref(5)
const ratingComment = ref('')
const newsForm = ref({ id: null, title: '', content: '', category: 'NEWS' })
const userAppointmentForm = ref({
  visitorName: '',
  visitorPhone: '',
  visitorCount: 1,
  visitDate: '',
  remark: ''
})
const artifactForm = ref({
  id: null,
  name: '',
  era: '',
  imageUrl: '',
  description: ''
})
const activityForm = ref({
  id: null,
  title: '',
  startTime: '',
  endTime: '',
  imageUrl: '',
  content: ''
})
const artifactDialogTitle = computed(() => artifactForm.value.id ? '编辑文物' : '添加文物')
const activityDialogTitle = computed(() => newsForm.value.id ? '编辑资讯' : '添加资讯')

const loadData = async () => {
  const id = route.params.id
  try {
    const [museumRes, artifactsRes, activitiesRes, newsRes, ratingsRes] = await Promise.all([
      museumApi.getById(id),
      artifactApi.getByMuseum(id),
      activityApi.getByMuseum(id),
      newsApi.getByMuseum(id),
      ratingApi.getByMuseum(id)
    ])
    museum.value = museumRes.data
    artifacts.value = artifactsRes.data
    activities.value = activitiesRes.data
    newsList.value = newsRes.data
    ratings.value = ratingsRes.data
  } catch (e) {
    ElMessage.error('加载数据失败')
  }
}

const renderMarkdown = (text) => {
  if (!text) return ''
  let html = text
    .replace(/^### (.*$)/gim, '<h3>$1</h3>')
    .replace(/^## (.*$)/gim, '<h2>$1</h2>')
    .replace(/^# (.*$)/gim, '<h1>$1</h1>')
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>')
    .replace(/!\[(.*?)\]\((.*?)\)/g, '<img alt="$1" src="$2" style="max-width:100%;">')
    .replace(/\[(.*?)\]\((.*?)\)/g, '<a href="$2" target="_blank">$1</a>')
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\n/g, '<br>')
  return html
}

const formatDate = (date) => {
  if (!date) return ''
  return date
}

const beforeUpload = (file) => {
  const isImage = file.type.startsWith('image/')
  const isLt2M = file.size / 1024 / 1024 < 2
  if (!isImage) {
    ElMessage.error('只能上传图片文件!')
    return false
  }
  if (!isLt2M) {
    ElMessage.error('图片大小不能超过 2MB!')
    return false
  }
  return true
}

const handleUploadSuccess = (response, type) => {
  const url = response.url || '/uploads/' + response
  if (type === 'artifact') {
    artifactForm.value.imageUrl = url
  } else {
    activityForm.value.imageUrl = url
  }
  ElMessage.success('上传成功')
}

const handleUploadError = () => {
  ElMessage.error('上传失败')
}

const openArtifactDialog = (artifact = null) => {
  artifactForm.value = artifact ? { ...artifact } : {
    id: null,
    name: '',
    era: '',
    imageUrl: '',
    description: ''
  }
  artifactDialogVisible.value = true
}

const saveArtifact = async () => {
  if (!artifactForm.value.name) {
    ElMessage.warning('请输入文物名称')
    return
  }
  try {
    if (artifactForm.value.id) {
      await artifactApi.update(artifactForm.value.id, artifactForm.value)
      ElMessage.success('更新成功')
    } else {
      await artifactApi.create(museum.value.id, artifactForm.value)
      ElMessage.success('添加成功')
    }
    artifactDialogVisible.value = false
    loadData()
  } catch (e) {
    ElMessage.error('操作失败')
  }
}

const deleteArtifact = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除该文物吗？', '提示', { type: 'warning' })
    await artifactApi.delete(id)
    ElMessage.success('删除成功')
    loadData()
  } catch (e) {
    if (e !== 'cancel') ElMessage.error('删除失败')
  }
}

const openActivityDialog = (activity = null) => {
  activityForm.value = activity ? { ...activity } : {
    id: null,
    title: '',
    startTime: '',
    endTime: '',
    imageUrl: '',
    content: ''
  }
  activityDialogVisible.value = true
}

const saveActivity = async () => {
  if (!activityForm.value.title) {
    ElMessage.warning('请输入活动标题')
    return
  }
  try {
    if (activityForm.value.id) {
      await activityApi.update(activityForm.value.id, activityForm.value)
      ElMessage.success('更新成功')
    } else {
      await activityApi.create(museum.value.id, activityForm.value)
      ElMessage.success('添加成功')
    }
    activityDialogVisible.value = false
    loadData()
  } catch (e) {
    ElMessage.error('操作失败')
  }
}

const deleteActivity = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除该活动吗？', '提示', { type: 'warning' })
    await activityApi.delete(id)
    ElMessage.success('删除成功')
    loadData()
  } catch (e) {
    if (e !== 'cancel') ElMessage.error('删除失败')
  }
}

onMounted(() => {
  loadData()
  loadCurrentUser()
  loadPendingCount()
})

const loadCurrentUser = () => {
  const user = localStorage.getItem('user')
  if (user) {
    currentUser.value = JSON.parse(user)
    isAdmin.value = currentUser.value && currentUser.value.role === 'ADMIN'
  }
}

const goToLogin = () => {
  router.push('/login')
}

const logout = () => {
  localStorage.removeItem('user')
  currentUser.value = null
  isAdmin.value = false
  ElMessage.success('已退出登录')
  router.push('/')
}

const goBack = () => {
  router.push('/')
}

const goToArtifactDetail = (id) => {
  router.push(`/museum/${museum.value.id}/artifact/${id}`)
}

const getCategoryName = (cat) => {
  const map = { NEWS: '资讯', NOTICE: '公告', EVENT: '活动' }
  return map[cat] || cat
}

const openNewsDialog = (news = null) => {
  newsForm.value = news ? { ...news } : { id: null, title: '', content: '', category: 'NEWS' }
  newsDialogVisible.value = true
}

const saveNews = async () => {
  if (!newsForm.value.title) {
    ElMessage.warning('请输入标题')
    return
  }
  try {
    await newsApi.create(museum.value.id, newsForm.value)
    ElMessage.success('保存成功')
    newsDialogVisible.value = false
    loadData()
  } catch (e) {
    ElMessage.error('操作失败')
  }
}

const deleteNews = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除该资讯吗？', '提示', { type: 'warning' })
    await newsApi.delete(id)
    ElMessage.success('删除成功')
    loadData()
  } catch (e) {
    if (e !== 'cancel') ElMessage.error('删除失败')
  }
}

const submitRating = async () => {
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  if (!user.id) {
    ElMessage.warning('请先登录')
    router.push('/login')
    return
  }
  if (!ratingComment.value || !ratingComment.value.trim()) {
    ElMessage.warning('请输入评价内容')
    return
  }
  try {
    await ratingApi.create(museum.value.id, {
      rating: newRating.value,
      comment: ratingComment.value,
      username: user.nickname || user.username
    })
    ElMessage.success('评分成功')
    ratingComment.value = ''
    newRating.value = 5
    loadData()
  } catch (e) {
    ElMessage.error('评分失败')
  }
}

const showAppointmentDialog = async () => {
  appointmentDialogVisible.value = true
  const res = await appointmentApi.getByMuseum(museum.value.id)
  appointments.value = res.data
}

const showMyAppointments = async () => {
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  if (!user.id) {
    ElMessage.warning('请先登录')
    return
  }
  const res = await appointmentApi.getUserAppointments(user.id)
  myAppointments.value = res.data
  myAppointmentDialogVisible.value = true
}

const loadPendingCount = async () => {
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  if (!user.id) return
  const res = await appointmentApi.getUserAppointments(user.id)
  pendingCount.value = res.data.filter(a => a.status === 'PENDING').length
}

const reviewAppointment = async (appointment, status) => {
  const { value } = await ElMessageBox.prompt('请输入审核备注', '审核确认', {
    confirmButtonText: '确定',
    cancelButtonText: '取消'
  })
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  await appointmentApi.review(appointment.id, {
    status,
    reviewRemark: value || '',
    reviewerName: user.nickname || user.username
  })
  ElMessage.success('审核成功')
  showAppointmentDialog()
}

const openAppointmentUserDialog = () => {
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  userAppointmentForm.value = {
    visitorName: user.nickname || '',
    visitorPhone: '',
    visitorCount: 1,
    visitDate: '',
    remark: ''
  }
  appointmentUserDialogVisible.value = true
}

const submitUserAppointment = async () => {
  if (!userAppointmentForm.value.visitorName || !userAppointmentForm.value.visitorPhone || !userAppointmentForm.value.visitDate) {
    ElMessage.warning('请填写完整信息')
    return
  }
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  try {
    await appointmentApi.create(museum.value.id, {
      ...userAppointmentForm.value,
      username: user.nickname || user.username,
      userId: user.id
    })
    ElMessage.success('预约成功，请等待审核')
    appointmentUserDialogVisible.value = false
  } catch (e) {
    ElMessage.error('预约失败')
  }
}
</script>