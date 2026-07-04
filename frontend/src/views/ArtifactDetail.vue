<template>
  <div v-if="artifact">
    <div class="artifact-detail-header">
      <el-button class="back-btn" type="primary" :icon="Back" circle @click="goBack" />
      <div class="detail-header-overlay">
        <h1>{{ artifact.name }}</h1>
        <div class="detail-info">
          <span v-if="artifact.era">
            <el-icon><Clock /></el-icon>
            {{ artifact.era }}
          </span>
        </div>
      </div>
    </div>

    <div class="detail-content">
      <el-card class="artifact-detail-card">
        <div v-if="artifact.imageUrl" class="artifact-detail-image">
          <img :src="artifact.imageUrl" alt="">
        </div>
        <div class="artifact-detail-desc">
          <h3>文物介绍</h3>
          <div class="md-content" v-html="renderMarkdown(artifact.description)"></div>
        </div>
      </el-card>

      <el-card class="review-card">
        <h3>观众评价</h3>
        
        <div class="review-form">
          <el-rate v-model="newReview.rating" :max="5" />
          <el-input
            v-model="newReview.content"
            type="textarea"
            :rows="3"
            placeholder="写下你的评价..."
          />
          <el-button type="primary" @click="submitReview">提交评价</el-button>
        </div>

        <div class="review-list">
          <div v-for="review in reviews" :key="review.id" class="review-item">
            <div class="review-header">
              <span class="review-user">{{ review.username || '游客' }}</span>
              <el-rate :value="review.rating" :max="5" disabled />
            </div>
            <p class="review-content">{{ review.content }}</p>
            <span class="review-time">{{ formatDate(review.createTime) }}</span>
          </div>
          <div v-if="reviews.length === 0" class="empty-reviews">
            暂无评价，快来抢先评价吧！
          </div>
        </div>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Back, Clock } from '@element-plus/icons-vue'
import { artifactApi, reviewApi } from '../api'

const route = useRoute()
const router = useRouter()
const artifact = ref(null)
const reviews = ref([])
const newReview = reactive({ rating: 5, content: '' })

const loadData = async () => {
  try {
    const res = await artifactApi.getById(route.params.id)
    artifact.value = res.data
    loadReviews()
  } catch (e) {
    ElMessage.error('加载文物详情失败')
  }
}

const loadReviews = async () => {
  try {
    const res = await reviewApi.getByArtifact(route.params.id)
    reviews.value = res.data
  } catch (e) {
    console.error('加载评价失败')
  }
}

const submitReview = async () => {
  if (!newReview.content) {
    ElMessage.warning('请填写评价内容')
    return
  }
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  try {
    await reviewApi.create(route.params.id, {
      content: newReview.content,
      rating: newReview.rating,
      username: user.nickname || user.username || '游客',
      userId: user.id
    })
    ElMessage.success('评价成功')
    newReview.content = ''
    newReview.rating = 5
    loadReviews()
  } catch (e) {
    ElMessage.error('评价失败')
  }
}

const renderMarkdown = (text) => {
  if (!text) return '<p>暂无介绍</p>'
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
  return date.substring(0, 10)
}

const goBack = () => {
  router.push(`/museum/${route.params.museumId}`)
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.artifact-detail-header {
  position: relative;
  height: 280px;
  background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
  overflow: hidden;
}

.artifact-detail-header .back-btn {
  position: absolute;
  top: 20px;
  left: 20px;
  z-index: 10;
}

.artifact-detail-header .detail-header-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: linear-gradient(transparent, rgba(0,0,0,0.7));
  padding: 40px;
  color: white;
}

.artifact-detail-header h1 {
  font-family: 'Noto Serif SC', serif;
  font-size: 2rem;
  margin-bottom: 10px;
}

.artifact-detail-card {
  max-width: 900px;
  margin: 0 auto 20px;
}

.artifact-detail-image {
  width: 100%;
  max-height: 400px;
  overflow: hidden;
  border-radius: 8px;
  margin-bottom: 30px;
}

.artifact-detail-image img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  background: #f5f5f5;
}

.artifact-detail-desc h3 {
  font-family: 'Noto Serif SC', serif;
  color: var(--primary-color);
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 2px solid var(--accent-color);
}

.review-card {
  max-width: 900px;
  margin: 0 auto;
}

.review-card h3 {
  font-family: 'Noto Serif SC', serif;
  color: var(--primary-color);
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 2px solid var(--accent-color);
}

.review-form {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 20px;
  padding: 15px;
  background: #f9f9f9;
  border-radius: 8px;
}

.review-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.review-item {
  padding: 15px;
  background: #f9f9f9;
  border-radius: 8px;
}

.review-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 8px;
}

.review-user {
  font-weight: bold;
  color: var(--primary-color);
}

.review-content {
  color: #555;
  line-height: 1.6;
}

.review-time {
  font-size: 12px;
  color: #999;
}

.empty-reviews {
  text-align: center;
  padding: 30px;
  color: #999;
}
</style>
