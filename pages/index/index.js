'use strict'

Page({
  data: {
    inputText: '',
    isAnalyzing: false,
    examples: [
      {
        id: 1,
        title: 'Work report',
        text: 'I feel my report is always placed last, and nobody really listens.',
        tag: 'Work'
      },
      {
        id: 2,
        title: 'Relationship check',
        text: 'You seem busy lately. I feel like you do not have time to reply.',
        tag: 'Relationship'
      },
      {
        id: 3,
        title: 'Feedback',
        text: 'The project is good overall, but some details could still improve.',
        tag: 'Work'
      },
      {
        id: 4,
        title: 'Friend conflict',
        text: 'Forget it. Even if I explain, you probably will not understand.',
        tag: 'Friend'
      }
    ],
    recentAnalyses: [],
    showHistory: false
  },

  onInput(e) {
    this.setData({
      inputText: e.detail.value
    })
  },

  onExampleTap(e) {
    const text = e.currentTarget.dataset.text || ''
    this.setData({ inputText: text })
    wx.showToast({
      title: 'Filled',
      icon: 'success',
      duration: 1000
    })
  },

  onAnalyzeTap() {
    const text = (this.data.inputText || '').trim()
    if (!text) {
      wx.showToast({
        title: 'Please enter text',
        icon: 'none',
        duration: 2000
      })
      return
    }

    this.setData({ isAnalyzing: true })

    const newAnalysis = {
      text,
      time: 'Just now',
      timestamp: Date.now()
    }
    const recentAnalyses = [newAnalysis, ...this.data.recentAnalyses].slice(0, 5)
    this.setData({
      isAnalyzing: false,
      recentAnalyses
    })

    const app = getApp()
    if (app && app.saveRecentAnalyses) {
      app.saveRecentAnalyses(recentAnalyses)
    }
    if (app && app.setPendingAnalysisText) {
      app.setPendingAnalysisText(text)
    }

    wx.switchTab({
      url: '/pages/result/result',
      fail: (err) => {
        wx.showToast({
          title: err && err.errMsg ? err.errMsg : 'Navigation failed',
          icon: 'none',
          duration: 2500
        })
      }
    })
  },

  onHistoryTap(e) {
    const index = e.currentTarget.dataset.index
    const item = this.data.recentAnalyses[index]
    if (!item) {
      return
    }
    this.setData({ inputText: item.text })
  },

  toggleHistory() {
    this.setData({
      showHistory: !this.data.showHistory
    })
  },

  onLoad() {
    const app = getApp()
    const recentAnalyses = app && app.globalData ? app.globalData.recentAnalyses || [] : []
    this.setData({ recentAnalyses })
  }
})
