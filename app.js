App({
  onLaunch() {
    // 小程序启动逻辑
    console.log('言外之意小程序启动 - 版本 1.0.0')
    
    // 检查系统信息
    try {
      const systemInfo = wx.getSystemInfoSync()
      console.log('系统信息:', {
        platform: systemInfo.platform,
        version: systemInfo.version,
        SDKVersion: systemInfo.SDKVersion
      })
    } catch (error) {
      console.warn('获取系统信息失败:', error)
    }
    
    // 初始化全局数据
    try {
      const recentAnalyses = wx.getStorageSync('recentAnalyses') || []
      this.globalData.recentAnalyses = recentAnalyses
      console.log('加载历史记录:', recentAnalyses.length, '条')
    } catch (error) {
      console.warn('加载历史记录失败:', error)
    }
  },
  
  onShow() {
    // 小程序显示时触发
    console.log('小程序显示')
  },
  
  onHide() {
    // 小程序隐藏时触发
    console.log('小程序隐藏')
  },
  
  onError(error) {
    // 全局错误处理
    console.error('小程序全局错误:', error)
  },
  
  globalData: {
    userInfo: null,
    apiKey: '',
    apiBaseUrl: 'http://127.0.0.1:5000',
    recentAnalyses: [],
    pendingAnalysisText: '' // 用于切换tab时传递分析文本
  },
  
  // 保存历史记录到本地存储
  saveRecentAnalyses(analyses) {
    try {
      wx.setStorageSync('recentAnalyses', analyses)
      this.globalData.recentAnalyses = analyses
      console.log('历史记录已保存:', analyses.length, '条')
    } catch (error) {
      console.error('保存历史记录失败:', error)
    }
  },

  // 设置待分析文本（用于tab切换时传递数据）
  setPendingAnalysisText(text) {
    try {
      this.globalData.pendingAnalysisText = text
      console.log('待分析文本已设置:', text.substring(0, 20) + '...')
    } catch (error) {
      console.error('设置待分析文本失败:', error)
    }
  },

  // 获取并清除待分析文本
  getPendingAnalysisText() {
    const text = this.globalData.pendingAnalysisText || ''
    this.globalData.pendingAnalysisText = ''
    console.log('获取待分析文本:', text.substring(0, 20) + '...')
    return text
  }
})
