// 统一路由：公开接口套限流，管理接口套鉴权
const express = require('express')
const router = express.Router()
const rateLimit = require('../middleware/rateLimit')
const { requireAuth } = require('../middleware/auth')

const auth = require('../controllers/authController')
const articles = require('../controllers/articleController')
const categories = require('../controllers/categoryController')
const questions = require('../controllers/questionController')
const misc = require('../controllers/miscController')

// 全部接口先过限流（六项检查之一）
router.use(rateLimit)

// 认证
router.post('/auth/login', auth.login)
router.get('/auth/me', requireAuth, auth.me)

// 文章：读公开，写鉴权
router.get('/articles', articles.list)
router.get('/articles/:id', articles.detail)
router.post('/articles', requireAuth, articles.create)
router.put('/articles/:id', requireAuth, articles.update)
router.delete('/articles/:id', requireAuth, articles.remove)

// 分类：读公开，写鉴权
router.get('/categories', categories.list)
router.post('/categories', requireAuth, categories.create)
router.put('/categories/:id', requireAuth, categories.update)
router.delete('/categories/:id', requireAuth, categories.remove)

// 问答：提交/列表公开，审核删除鉴权
router.get('/questions', questions.list)
router.post('/questions', questions.submit)
router.get('/admin/questions', requireAuth, questions.listAll)
router.put('/questions/:id', requireAuth, questions.answer)
router.delete('/questions/:id', requireAuth, questions.remove)

// 统计与素材
router.get('/stats', requireAuth, misc.stats)
router.get('/assets/audio', misc.assetsAudio)

module.exports = router
