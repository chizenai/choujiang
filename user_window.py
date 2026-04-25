import sys
from datetime import datetime
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QMessageBox, QComboBox,
    QGroupBox, QTableWidget, QTableWidgetItem, QHeaderView, QStackedWidget
)
from PyQt6.QtCore import Qt, QTimer, QSize, pyqtSignal
from PyQt6.QtGui import QFont, QFontDatabase
from styles import (
    MAIN_WINDOW_STYLE, TITLE_LABEL_STYLE, SUBTITLE_LABEL_STYLE,
    EMPHASIS_LABEL_STYLE, LOTTERY_BUTTON_STYLE, LARGE_BUTTON_STYLE
)
from database import db

class UserWindow(QMainWindow):
    go_back_signal = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.current_user = None
        self.current_event = None
        self.drawing = False
        self.draw_timer = QTimer()
        self.draw_timer.timeout.connect(self.update_draw_animation)
        
        # 分页相关变量
        self.user_current_page = 1
        self.user_total_pages = 1
        self.user_page_size = 30
        
        self.setWindowTitle("活动抽奖系统 - 用户端")
        self.setMinimumSize(1000, 700)
        self.setStyleSheet(MAIN_WINDOW_STYLE)
        
        self.init_ui()
    
    def init_ui(self):
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(30, 30, 30, 30)
        
        # 标题区域
        title_layout = QHBoxLayout()
        
        title_label = QLabel("🎊 用户端 🎊")
        title_label.setStyleSheet(TITLE_LABEL_STYLE)
        title_label.setFont(QFont("Microsoft YaHei", 28, QFont.Weight.Bold))
        title_layout.addWidget(title_label)
        
        title_layout.addStretch()
        
        # 返回按钮
        back_button = QPushButton("返回主界面")
        back_button.setStyleSheet("""
            QPushButton {
                background-color: #909399;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #a6a9ad;
            }
            QPushButton:pressed {
                background-color: #82848a;
            }
        """)
        back_button.clicked.connect(self.go_back)
        title_layout.addWidget(back_button)
        
        main_layout.addLayout(title_layout)
        
        # 分隔线
        separator = QLabel()
        separator.setStyleSheet("background-color: #e4e7ed; max-height: 2px;")
        main_layout.addWidget(separator)
        
        # 创建堆叠窗口
        self.stacked_widget = QStackedWidget()
        
        # 登录页面
        self.login_page = self.create_login_page()
        self.stacked_widget.addWidget(self.login_page)
        
        # 主功能页面
        self.main_page = self.create_main_page()
        self.stacked_widget.addWidget(self.main_page)
        
        main_layout.addWidget(self.stacked_widget)
    
    def create_login_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(30)
        layout.setContentsMargins(100, 100, 100, 100)
        
        # 登录标题
        login_title = QLabel("用户登录")
        login_title.setStyleSheet(TITLE_LABEL_STYLE)
        login_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        login_title.setFont(QFont("Microsoft YaHei", 32, QFont.Weight.Bold))
        layout.addWidget(login_title)
        
        layout.addStretch()
        
        # 用户ID输入
        user_id_layout = QVBoxLayout()
        user_id_layout.setSpacing(10)
        
        user_id_label = QLabel("请输入您的用户ID:")
        user_id_label.setFont(QFont("Microsoft YaHei", 16))
        user_id_layout.addWidget(user_id_label)
        
        self.user_id_input = QLineEdit()
        self.user_id_input.setPlaceholderText("请输入用户ID，如：U001")
        self.user_id_input.setMinimumHeight(50)
        self.user_id_input.setFont(QFont("Microsoft YaHei", 16))
        user_id_layout.addWidget(self.user_id_input)
        
        layout.addLayout(user_id_layout)
        
        layout.addStretch()
        
        # 登录按钮
        login_button = QPushButton("登 录")
        login_button.setMinimumHeight(60)
        login_button.setStyleSheet(LARGE_BUTTON_STYLE)
        login_button.setFont(QFont("Microsoft YaHei", 18, QFont.Weight.Bold))
        login_button.clicked.connect(self.login)
        layout.addWidget(login_button)
        
        layout.addStretch()
        
        # 提示信息
        hint_label = QLabel("提示：如果您是新用户，系统将自动注册您的信息")
        hint_label.setStyleSheet("color: #909399; font-size: 14px;")
        hint_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(hint_label)
        
        return page
    
    def create_main_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(20)
        
        # 用户信息显示
        user_info_group = QGroupBox("用户信息")
        user_info_layout = QHBoxLayout(user_info_group)
        user_info_layout.setSpacing(20)
        
        self.user_name_label = QLabel("姓名：")
        self.user_name_label.setFont(QFont("Microsoft YaHei", 14))
        user_info_layout.addWidget(self.user_name_label)
        
        self.user_id_label = QLabel("用户ID：")
        self.user_id_label.setFont(QFont("Microsoft YaHei", 14))
        user_info_layout.addWidget(self.user_id_label)
        
        user_info_layout.addStretch()
        
        layout.addWidget(user_info_group)
        
        # 活动选择和抽奖区域
        lottery_group = QGroupBox("抽奖活动")
        lottery_layout = QVBoxLayout(lottery_group)
        lottery_layout.setSpacing(20)
        
        # 活动选择
        event_layout = QHBoxLayout()
        event_layout.setSpacing(15)
        
        event_label = QLabel("选择活动：")
        event_label.setFont(QFont("Microsoft YaHei", 14))
        event_layout.addWidget(event_label)
        
        self.event_combo = QComboBox()
        self.event_combo.setMinimumWidth(400)
        self.event_combo.setMinimumHeight(40)
        self.event_combo.setFont(QFont("Microsoft YaHei", 14))
        self.event_combo.currentIndexChanged.connect(self.on_event_changed)
        event_layout.addWidget(self.event_combo)
        
        refresh_button = QPushButton("刷新活动")
        refresh_button.setMinimumHeight(40)
        refresh_button.clicked.connect(self.refresh_events)
        event_layout.addWidget(refresh_button)
        
        event_layout.addStretch()
        lottery_layout.addLayout(event_layout)
        
        # 活动详情显示
        self.event_detail_label = QLabel("请选择一个活动查看详情")
        self.event_detail_label.setStyleSheet("color: #606266; font-size: 14px; padding: 10px;")
        self.event_detail_label.setWordWrap(True)
        lottery_layout.addWidget(self.event_detail_label)
        
        # 奖品显示
        prizes_group = QGroupBox("奖品信息")
        prizes_layout = QVBoxLayout(prizes_group)
        
        self.prizes_table = QTableWidget()
        self.prizes_table.setColumnCount(4)
        self.prizes_table.setHorizontalHeaderLabels(["奖项", "奖品名称", "总数量", "剩余数量"])
        self.prizes_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.prizes_table.setMinimumHeight(150)
        self.prizes_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        prizes_layout.addWidget(self.prizes_table)
        
        lottery_layout.addWidget(prizes_group)
        
        # 抽奖区域
        draw_layout = QVBoxLayout()
        draw_layout.setSpacing(20)
        
        # 抽奖动画显示
        self.draw_result_label = QLabel("🎰 点击下方按钮开始抽奖 🎰")
        self.draw_result_label.setStyleSheet("""
            QLabel {
                color: #409EFF;
                font-size: 32px;
                font-weight: bold;
                padding: 30px;
                border: 3px dashed #409EFF;
                border-radius: 20px;
                background-color: #ecf5ff;
            }
        """)
        self.draw_result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.draw_result_label.setMinimumHeight(100)
        draw_layout.addWidget(self.draw_result_label)
        
        # 抽奖按钮
        self.draw_button = QPushButton("🎲 开始抽奖 🎲")
        self.draw_button.setMinimumHeight(80)
        self.draw_button.setStyleSheet(LOTTERY_BUTTON_STYLE)
        self.draw_button.setFont(QFont("Microsoft YaHei", 24, QFont.Weight.Bold))
        self.draw_button.clicked.connect(self.start_draw)
        self.draw_button.setEnabled(False)
        draw_layout.addWidget(self.draw_button)
        
        lottery_layout.addLayout(draw_layout)
        
        layout.addWidget(lottery_group)
        
        # 抽奖记录
        records_group = QGroupBox("我的抽奖记录")
        records_layout = QVBoxLayout(records_group)
        
        self.records_table = QTableWidget()
        self.records_table.setColumnCount(5)
        self.records_table.setHorizontalHeaderLabels(["活动名称", "抽奖时间", "是否中奖", "奖品", "奖项"])
        self.records_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.records_table.setMinimumHeight(150)
        self.records_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        records_layout.addWidget(self.records_table)
        
        # 分页控件
        pagination_layout = QHBoxLayout()
        
        self.user_prev_page_button = QPushButton("上一页")
        self.user_prev_page_button.setMinimumHeight(30)
        self.user_prev_page_button.clicked.connect(self.user_prev_page)
        pagination_layout.addWidget(self.user_prev_page_button)
        
        self.user_page_info_label = QLabel("第 1 页 / 共 1 页")
        self.user_page_info_label.setFont(QFont("Microsoft YaHei", 11))
        pagination_layout.addWidget(self.user_page_info_label)
        
        self.user_next_page_button = QPushButton("下一页")
        self.user_next_page_button.setMinimumHeight(30)
        self.user_next_page_button.clicked.connect(self.user_next_page)
        pagination_layout.addWidget(self.user_next_page_button)
        
        pagination_layout.addStretch()
        
        records_layout.addLayout(pagination_layout)
        
        layout.addWidget(records_group)
        
        return page
    
    def login(self):
        user_id = self.user_id_input.text().strip()
        
        if not user_id:
            QMessageBox.warning(self, "提示", "请输入用户ID！")
            return
        
        # 查找用户
        user = db.get_user_by_user_id(user_id)
        
        if user:
            self.current_user = user
            self.show_user_info()
            self.stacked_widget.setCurrentWidget(self.main_page)
            self.refresh_events()
            self.refresh_records()
        else:
            # 新用户，提示注册
            reply = QMessageBox.question(
                self, "新用户",
                f"检测到您是新用户，用户ID：{user_id}\n是否注册并继续？",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                # 注册新用户
                name = f"用户{user_id}"
                if db.add_user(user_id, name):
                    user = db.get_user_by_user_id(user_id)
                    self.current_user = user
                    self.show_user_info()
                    self.stacked_widget.setCurrentWidget(self.main_page)
                    self.refresh_events()
                    self.refresh_records()
                    QMessageBox.information(self, "成功", "注册成功！欢迎使用抽奖系统。")
                else:
                    QMessageBox.critical(self, "错误", "注册失败，请重试！")
    
    def show_user_info(self):
        if self.current_user:
            self.user_name_label.setText(f"姓名：{self.current_user['name']}")
            self.user_id_label.setText(f"用户ID：{self.current_user['user_id']}")
    
    def refresh_events(self):
        self.event_combo.clear()
        
        # 获取用户端可见的活动（包括进行中和即将开始）
        visible_events = db.get_visible_events()
        
        if not visible_events:
            self.event_combo.addItem("暂无可用活动", None)
            self.draw_button.setEnabled(False)
            return
        
        # 状态映射
        status_labels = {
            'active': '进行中',
            'upcoming': '即将开始',
            'ended': '已结束',
            'pending': '待开始'
        }
        
        for event in visible_events:
            display_status = event.get('display_status', event.get('status', 'pending'))
            status_label = status_labels.get(display_status, display_status)
            self.event_combo.addItem(
                f"{event['name']} [{status_label}] ({event['start_time']} - {event['end_time']})",
                event['id']
            )
        
        self.event_combo.setCurrentIndex(0)
    
    def on_event_changed(self, index):
        event_id = self.event_combo.currentData()
        
        if event_id is None:
            self.event_detail_label.setText("暂无可用活动")
            self.prizes_table.setRowCount(0)
            self.draw_button.setEnabled(False)
            return
        
        # 获取活动详情
        event = db.get_event_by_id(event_id)
        if event:
            # 计算显示状态
            display_status = db.get_event_display_status(event)
            
            # 状态映射
            status_labels = {
                'active': '进行中',
                'upcoming': '即将开始',
                'ended': '已结束',
                'pending': '待开始'
            }
            
            status_label = status_labels.get(display_status, display_status)
            
            detail_text = f"活动名称：{event['name']}\n"
            detail_text += f"活动时间：{event['start_time']} 至 {event['end_time']}\n"
            detail_text += f"活动状态：{status_label}\n"
            
            if display_status == 'upcoming':
                try:
                    start_time = datetime.strptime(event['start_time'], '%Y-%m-%d %H:%M:%S')
                    now = datetime.now()
                    days_left = (start_time - now).days
                    hours_left = int((start_time - now).total_seconds() / 3600)
                    if days_left > 0:
                        detail_text += f"距离开始还有：{days_left} 天\n"
                    else:
                        detail_text += f"距离开始还有：{hours_left} 小时\n"
                except:
                    pass
            
            if event['description']:
                detail_text += f"活动描述：{event['description']}"
            self.event_detail_label.setText(detail_text)
        
        # 刷新奖品列表
        self.refresh_prizes(event_id)
        
        # 检查活动状态和用户参与情况
        if self.current_user and event:
            display_status = db.get_event_display_status(event)
            
            # 检查用户是否已经参与过该活动
            records = db.get_user_lottery_records(self.current_user['id'])
            has_participated = any(r['event_id'] == event_id for r in records)
            
            if has_participated:
                self.draw_button.setEnabled(False)
                self.draw_button.setText("您已参与过该活动")
            elif display_status == 'upcoming':
                # 即将开始的活动，禁止抽奖
                self.draw_button.setEnabled(False)
                self.draw_button.setText("活动尚未开始")
            elif display_status == 'active':
                # 进行中的活动，可以抽奖
                self.draw_button.setEnabled(True)
                self.draw_button.setText("🎲 开始抽奖 🎲")
            else:
                self.draw_button.setEnabled(False)
                self.draw_button.setText("活动已结束")
        else:
            self.draw_button.setEnabled(False)
    
    def refresh_prizes(self, event_id):
        prizes = db.get_prizes_by_event(event_id)
        
        self.prizes_table.setRowCount(len(prizes))
        
        for i, prize in enumerate(prizes):
            self.prizes_table.setItem(i, 0, QTableWidgetItem(prize['level']))
            self.prizes_table.setItem(i, 1, QTableWidgetItem(prize['name']))
            self.prizes_table.setItem(i, 2, QTableWidgetItem(str(prize['quantity'])))
            remaining = prize['quantity'] - prize['won_quantity']
            self.prizes_table.setItem(i, 3, QTableWidgetItem(str(remaining)))
        
        # 设置表格样式
        for i in range(self.prizes_table.rowCount()):
            for j in range(self.prizes_table.columnCount()):
                item = self.prizes_table.item(i, j)
                if item:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
    
    def refresh_records(self):
        if not self.current_user:
            return
        
        # 使用分页查询
        records, self.user_total_pages = db.get_user_lottery_records_paginated(
            self.current_user['id'], self.user_current_page, self.user_page_size
        )
        
        self.records_table.setRowCount(len(records))
        
        for i, record in enumerate(records):
            self.records_table.setItem(i, 0, QTableWidgetItem(record.get('event_name', '')))
            self.records_table.setItem(i, 1, QTableWidgetItem(record.get('draw_time', '')))
            is_winner = "是" if record.get('is_winner') else "否"
            self.records_table.setItem(i, 2, QTableWidgetItem(is_winner))
            self.records_table.setItem(i, 3, QTableWidgetItem(record.get('prize_name', '')))
            self.records_table.setItem(i, 4, QTableWidgetItem(record.get('level', '')))
        
        # 设置表格样式
        for i in range(self.records_table.rowCount()):
            for j in range(self.records_table.columnCount()):
                item = self.records_table.item(i, j)
                if item:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # 更新分页信息
        self.update_user_pagination_info()
    
    def update_user_pagination_info(self):
        """更新用户端分页信息显示"""
        self.user_page_info_label.setText(f"第 {self.user_current_page} 页 / 共 {self.user_total_pages} 页")
        
        # 更新按钮状态
        self.user_prev_page_button.setEnabled(self.user_current_page > 1)
        self.user_next_page_button.setEnabled(self.user_current_page < self.user_total_pages)
    
    def user_prev_page(self):
        """用户端上一页"""
        if self.user_current_page > 1:
            self.user_current_page -= 1
            self.refresh_records()
    
    def user_next_page(self):
        """用户端下一页"""
        if self.user_current_page < self.user_total_pages:
            self.user_current_page += 1
            self.refresh_records()
    
    def start_draw(self):
        if self.drawing:
            return
        
        event_id = self.event_combo.currentData()
        if event_id is None or not self.current_user:
            return
        
        self.drawing = True
        self.draw_button.setEnabled(False)
        
        # 开始抽奖动画
        self.animation_texts = ["🎰 抽奖中...", "🎲 正在摇号...", "✨ 好运降临...", "🌟 结果即将揭晓..."]
        self.animation_index = 0
        self.draw_timer.start(200)
        
        # 3秒后执行实际抽奖
        QTimer.singleShot(3000, lambda: self.execute_draw(event_id))
    
    def update_draw_animation(self):
        if not self.drawing:
            return
        
        text = self.animation_texts[self.animation_index % len(self.animation_texts)]
        self.draw_result_label.setText(text)
        self.animation_index += 1
    
    def execute_draw(self, event_id):
        self.draw_timer.stop()
        self.drawing = False
        
        # 执行抽奖
        result = db.draw_lottery(event_id, self.current_user['id'])
        
        if result is None:
            self.draw_result_label.setText("❌ 您已参与过该活动")
            self.draw_result_label.setStyleSheet("""
                QLabel {
                    color: #F56C6C;
                    font-size: 28px;
                    font-weight: bold;
                    padding: 30px;
                    border: 3px dashed #F56C6C;
                    border-radius: 20px;
                    background-color: #fef0f0;
                }
            """)
            self.draw_button.setEnabled(False)
            self.draw_button.setText("您已参与过该活动")
            return
        
        if result['is_winner']:
            prize = result['prize']
            self.show_congratulation(prize)
        else:
            self.draw_result_label.setText("😢 很遗憾，您没有中奖\n下次好运！")
            self.draw_result_label.setStyleSheet("""
                QLabel {
                    color: #909399;
                    font-size: 28px;
                    font-weight: bold;
                    padding: 30px;
                    border: 3px dashed #909399;
                    border-radius: 20px;
                    background-color: #f4f4f5;
                }
            """)
            self.draw_button.setEnabled(False)
            self.draw_button.setText("您已参与过该活动")
        
        # 刷新记录
        self.refresh_records()
        self.refresh_prizes(event_id)
    
    def show_congratulation(self, prize):
        from congratulation_window import CongratulationWindow
        self.congratulation_window = CongratulationWindow(self.current_user, prize)
        self.congratulation_window.show()
        
        # 更新当前界面
        self.draw_result_label.setText(f"🎉 恭喜您获得 {prize['level']}：{prize['name']}！")
        self.draw_result_label.setStyleSheet("""
            QLabel {
                color: #67C23A;
                font-size: 24px;
                font-weight: bold;
                padding: 30px;
                border: 3px solid #67C23A;
                border-radius: 20px;
                background-color: #f0f9eb;
            }
        """)
        self.draw_button.setEnabled(False)
        self.draw_button.setText("您已参与过该活动")
    
    def go_back(self):
        self.close()
        self.go_back_signal.emit()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UserWindow()
    window.show()
    sys.exit(app.exec())
