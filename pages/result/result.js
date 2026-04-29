'use strict'

const EMPTY_ANALYSIS = {
  text: '',
  prototype: {
    name: '',
    tag: '',
    description: ''
  },
  motivation: {
    levels: []
  },
  cognitive: {
    count: 0,
    list: []
  },
  emotion: {
    complexity: '',
    list: []
  },
  interpersonal: {
    power: '',
    action: '',
    invitation: ''
  },
  instruction: '',
  suggestions: []
}

Page({
  data: {
    analysisData: EMPTY_ANALYSIS,
    isLoading: false,
    errorMessage: ''
  },

  onLoad(options) {
    wx.setNavigationBarTitle({
      title: 'Analysis'
    })
    this.loadAnalysis(options)
  },

  onShow() {
    if (!this.data.analysisData.text && !this.data.isLoading) {
      this.loadAnalysis({})
    }
  },

  getApiBaseUrl() {
    const app = getApp()
    return app && app.globalData && app.globalData.apiBaseUrl
      ? app.globalData.apiBaseUrl
      : 'http://127.0.0.1:5000'
  },

  getTextFromOptions(options) {
    if (options && options.text) {
      try {
        return decodeURIComponent(options.text)
      } catch (error) {
        return options.text
      }
    }

    const app = getApp()
    if (app && app.getPendingAnalysisText) {
      return app.getPendingAnalysisText()
    }

    return ''
  },

  loadAnalysis(options) {
    const textToAnalyze = this.getTextFromOptions(options).trim()
    if (!textToAnalyze) {
      this.setData({
        errorMessage: 'No text to analyze.'
      })
      return
    }

    this.fetchAnalysisFromApi(textToAnalyze)
  },

  fetchAnalysisFromApi(text) {
    this.setData({
      isLoading: true,
      errorMessage: '',
      analysisData: {
        ...EMPTY_ANALYSIS,
        text
      }
    })

    wx.request({
      url: `${this.getApiBaseUrl()}/api/analyze`,
      method: 'POST',
      timeout: 10000,
      header: {
        'content-type': 'application/json'
      },
      data: {
        text
      },
      success: (res) => {
        const body = res.data || {}
        if (res.statusCode < 200 || res.statusCode >= 300 || body.success !== true || !body.data) {
          this.setData({
            isLoading: false,
            errorMessage: body.error || `API request failed: ${res.statusCode}`
          })
          return
        }

        this.setData({
          isLoading: false,
          errorMessage: '',
          analysisData: this.normalizeAnalysisData(body.data, text)
        })
      },
      fail: (err) => {
        this.setData({
          isLoading: false,
          errorMessage: `API unavailable: ${err.errMsg || 'request failed'}`
        })
      }
    })
  },

  normalizeAnalysisData(data, fallbackText) {
    const safeData = data || {}
    const prototype = safeData.prototype || {}
    const motivation = safeData.motivation || {}
    const cognitive = safeData.cognitive || {}
    const emotion = safeData.emotion || {}
    const interpersonal = safeData.interpersonal || {}

    return {
      text: safeData.text || fallbackText,
      prototype: {
        name: prototype.name || 'Unrecognized',
        tag: prototype.tag || 'No tag',
        description: prototype.description || 'The API did not return a core pattern description.'
      },
      motivation: {
        levels: Array.isArray(motivation.levels) ? motivation.levels : []
      },
      cognitive: {
        count: Number(cognitive.count || 0),
        list: Array.isArray(cognitive.list) ? cognitive.list : []
      },
      emotion: {
        complexity: emotion.complexity || '',
        list: Array.isArray(emotion.list) ? emotion.list : []
      },
      interpersonal: {
        power: interpersonal.power || '',
        action: interpersonal.action || '',
        invitation: interpersonal.invitation || ''
      },
      instruction: safeData.instruction || '',
      suggestions: Array.isArray(safeData.suggestions) ? safeData.suggestions : []
    }
  },

  onBackTap() {
    wx.switchTab({
      url: '/pages/index/index'
    })
  },

  onShareTap() {
    wx.showActionSheet({
      itemList: ['Copy result'],
      success: () => {
        this.copyAnalysis()
      }
    })
  },

  saveAsImage() {
    wx.showToast({
      title: 'Image export unavailable',
      icon: 'none'
    })
  },

  copyAnalysis() {
    wx.setClipboardData({
      data: this.formatAnalysisForCopy(),
      success: () => {
        wx.showToast({
          title: 'Copied',
          icon: 'success'
        })
      }
    })
  },

  formatAnalysisForCopy() {
    const data = this.data.analysisData
    return [
      'GuestuTalk Analysis',
      '',
      `Text: ${data.text}`,
      `Core Pattern: ${data.prototype.name} / ${data.prototype.tag}`,
      data.prototype.description,
      '',
      'Motivation:',
      ...data.motivation.levels.map((item) => `- ${item.level}: ${item.content}`),
      '',
      'Suggestions:',
      ...data.suggestions.map((item, index) => `${index + 1}. ${item}`)
    ].join('\n')
  },

  shareToFriend() {
    wx.showShareMenu({
      withShareTicket: true
    })
  },

  onReanalyzeTap() {
    wx.switchTab({
      url: '/pages/index/index'
    })
  },

  onShareAppMessage() {
    const text = this.data.analysisData.text || ''
    return {
      title: 'GuestuTalk Analysis',
      path: `/pages/result/result?text=${encodeURIComponent(text)}`
    }
  }
})
