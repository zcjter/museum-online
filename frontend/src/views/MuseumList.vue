<template>
  <div>
    <div class="page-header">
      <h1>在线博物馆系统</h1>
      <p>探索历史与文化的殿堂</p>
      <div class="header-actions">
        <el-button v-if="!currentUser" type="primary" @click="goToLogin">登录</el-button>
        <el-dropdown v-else trigger="click">
          <el-button type="primary">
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
      <div class="search-bar">
        <el-input
          v-model="searchKeyword"
          placeholder="搜索博物馆名称..."
          prefix-icon="Search"
          @input="handleSearch"
          clearable
        />
      </div>
    </div>

    <div class="museum-grid">
      <div
        v-for="museum in museums"
        :key="museum.id"
        class="museum-card"
        @click="goToDetail(museum.id)"
      >
        <div class="museum-card-image">
          <img v-if="museum.imageUrl" :src="museum.imageUrl" alt="">
          <el-icon v-else class="placeholder-icon" :size="60"><OfficeBuilding /></el-icon>
        </div>
        <div class="museum-card-content">
          <h3 class="museum-card-title">{{ museum.name }}</h3>
          <div class="museum-card-location">
            <el-icon><Location /></el-icon>
            {{ museum.location || '未设置地址' }}
          </div>
          <p class="museum-card-desc">
            {{ museum.description ? museum.description.substring(0, 120) + '...' : '暂无介绍' }}
          </p>
        </div>
        <div class="museum-card-actions" @click.stop>
          <el-button type="primary" size="small" @click="goToDetail(museum.id)">
            <el-icon><View /></el-icon> 查看详情
          </el-button>
          <el-button v-if="isAdmin" type="warning" size="small" @click="openEditDialog(museum)">
            <el-icon><Edit /></el-icon> 编辑
          </el-button>
          <el-button v-if="isAdmin" type="danger" size="small" @click="handleDelete(museum.id)">
            <el-icon><Delete /></el-icon> 删除
          </el-button>
        </div>
      </div>
    </div>

    <el-button
      v-if="isAdmin"
      class="add-fab"
      type="primary"
      :icon="Plus"
      circle
      size="large"
      @click="openAddDialog"
    />

    <el-dialog
      v-model="dialogVisible"
      :title="dialogTitle"
      width="700px"
      :close-on-click-modal="false"
    >
      <el-form :model="form" label-width="100px" ref="formRef">
        <div class="form-section">
          <div class="form-section-title">基本信息</div>
        </div>
        <el-form-item label="博物馆名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入博物馆名称" />
        </el-form-item>
        <el-form-item label="所在地" prop="location">
          <el-input v-model="form.location" placeholder="请输入博物馆地址" />
        </el-form-item>
        <el-form-item label="开放时间" prop="openingHours">
          <el-input v-model="form.openingHours" placeholder="如：09:00-17:00（周一闭馆）" />
        </el-form-item>
        <el-form-item label="联系电话" prop="contactPhone">
          <el-input v-model="form.contactPhone" placeholder="请输入联系电话" />
        </el-form-item>
        <el-form-item label="封面图片" prop="imageUrl">
          <el-upload
            class="avatar-uploader"
            action="/api/upload"
            :show-file-list="false"
            :on-success="handleUploadSuccess"
            :on-error="handleUploadError"
            :before-upload="beforeUpload"
          >
            <img v-if="form.imageUrl" :src="form.imageUrl" class="avatar" />
            <el-icon v-else class="avatar-uploader-icon"><Plus /></el-icon>
          </el-upload>
          <div v-if="form.imageUrl" style="margin-top: 10px;">
            <el-button size="small" type="danger" text @click="form.imageUrl = ''">删除图片</el-button>
          </div>
        </el-form-item>
        <div class="form-section">
          <div class="form-section-title">博物馆介绍（Markdown）</div>
        </div>
        <el-form-item prop="description">
          <el-input
            v-model="form.description"
            type="textarea"
            :rows="12"
            placeholder="使用Markdown格式编写博物馆介绍..."
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <div v-if="museums.length === 0" class="empty-state">
      <el-icon :size="80"><OfficeBuilding /></el-icon>
      <p>暂无博物馆，请添加第一个博物馆</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus, ArrowDown } from '@element-plus/icons-vue'
import { OfficeBuilding, Location, Edit, Delete, View } from '@element-plus/icons-vue'
import { museumApi } from '../api'

const router = useRouter()
const museums = ref([])
const searchKeyword = ref('')
const dialogVisible = ref(false)
const dialogTitle = ref('添加博物馆')
const formRef = ref(null)
const form = ref({
  id: null,
  name: '',
  location: '',
  openingHours: '',
  contactPhone: '',
  imageUrl: '',
  description: ''
})
const currentUser = ref(null)

const isAdmin = computed(() => {
  return currentUser.value && currentUser.value.role === 'ADMIN'
})

const loadCurrentUser = () => {
  const user = localStorage.getItem('user')
  if (user) {
    currentUser.value = JSON.parse(user)
  }
}

const loadMuseums = async () => {
  try {
    const res = await museumApi.getAll(searchKeyword.value)
    museums.value = res.data
  } catch (e) {
    ElMessage.error('加载失败')
  }
}

const handleSearch = () => {
  loadMuseums()
}

const goToDetail = (id) => {
  router.push(`/museum/${id}`)
}

const openAddDialog = () => {
  dialogTitle.value = '添加博物馆'
  form.value = {
    id: null,
    name: '',
    location: '',
    openingHours: '',
    contactPhone: '',
    imageUrl: '',
    description: ''
  }
  dialogVisible.value = true
}

const openEditDialog = (museum) => {
  dialogTitle.value = '编辑博物馆'
  form.value = { ...museum }
  dialogVisible.value = true
}

const handleSubmit = async () => {
  if (!form.value.name) {
    ElMessage.warning('请输入博物馆名称')
    return
  }
  try {
    if (form.value.id) {
      await museumApi.update(form.value.id, form.value)
      ElMessage.success('更新成功')
    } else {
      await museumApi.create(form.value)
      ElMessage.success('添加成功')
    }
    dialogVisible.value = false
    loadMuseums()
  } catch (e) {
    ElMessage.error('操作失败')
  }
}

const handleDelete = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除该博物馆吗？', '提示', { type: 'warning' })
    await museumApi.delete(id)
    ElMessage.success('删除成功')
    loadMuseums()
  } catch (e) {
    if (e !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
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

const handleUploadSuccess = (response, file) => {
  form.value.imageUrl = response.url || '/uploads/' + response
  ElMessage.success('上传成功')
}

const handleUploadError = () => {
  ElMessage.error('上传失败')
}

onMounted(() => {
  loadMuseums()
  loadCurrentUser()
})

const goToLogin = () => {
  router.push('/login')
}

const logout = () => {
  localStorage.removeItem('user')
  currentUser.value = null
  ElMessage.success('已退出登录')
}
</script>