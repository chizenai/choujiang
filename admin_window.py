import sys
from datetime import datetime, date
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QMessageBox, QComboBox,
    QGroupBox, QTableWidget, QTableWidgetItem, QHeaderView, QTabWidget,
    QDateEdit, QTimeEdit, QSpinBox, QTextEdit, QSplitter, QFileDialog
)
from PyQt6.QtCore import Qt, QDate, QTime, QSize, pyqtSignal
from PyQt6.QtGui import QFont
from styles import (
    MAIN_WINDOW_STYLE, TITLE_LABEL_STYLE, SUBTITLE_LABEL_STYLE,
    SUCCESS_BUTTON_STYLE, DANGER_BUTTON_STYLE, WARNING_BUTTON_STYLE
)
from database import db
from export_utils import export_to_excel, export_to_csv, import_users_from_file

class AdminWindow(QMainWindow):
    go_back_signal = pyqtSignal()
    
    def __init__(self, admin_info):
        super().__init__()
        self.admin_info = admin_info
        self.current_event = None
        
        self.setWindowTitle("活动抽奖系统 - 管理员端")
        self.setMinimumSize(1200, 800)
        self.setStyleSheet(MAIN_WINDOW_STYLE)
        
        self.init_ui()
    
    def init_ui(self):
        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # 标题区域
        title_layout = QHBoxLayout()
        
        title_label = QLabel("🎛️ 管理员端")
        title_label.setStyleSheet(TITLE_LABEL_STYLE)
        title_label.setFont(QFont("Microsoft YaHei", 24, QFont.Weight.Bold))
        title_layout.addWidget(title_label)
        
        title_layout.addStretch()
        
        # 管理员信息
        admin_label = QLabel(f"👤 当前管理员：{self.admin_info['name']}")
        admin_label.setStyleSheet("color: #606266; font-size: 14px;")
        title_layout.addWidget(admin_label)
        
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
        
        # 创建标签页
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: 2px solid #e4e7ed;
                border-radius: 8px;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #f5f7fa;
                color: #606266;
                border: 2px solid #e4e7ed;
                border-bottom: none;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                padding: 12px 25px;
                margin-right: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background-color: white;
                color: #409EFF;
                border-bottom: 2px solid #409EFF;
            }
            QTabBar::tab:hover {
                background-color: #ecf5ff;
            }
        """)
        
        # 活动管理标签页
        self.event_tab = self.create_event_tab()
        self.tab_widget.addTab(self.event_tab, "📅 活动管理")
        
        # 奖品管理标签页
        self.prize_tab = self.create_prize_tab()
        self.tab_widget.addTab(self.prize_tab, "🎁 奖品管理")
        
        # 用户管理标签页
        self.user_tab = self.create_user_tab()
        self.tab_widget.addTab(self.user_tab, "👥 用户管理")
        
        # 抽奖记录标签页
        self.record_tab = self.create_record_tab()
        self.tab_widget.addTab(self.record_tab, "📊 抽奖记录")
        
        # 数据导出标签页
        self.export_tab = self.create_export_tab()
        self.tab_widget.addTab(self.export_tab, "💾 数据导出")
        
        main_layout.addWidget(self.tab_widget)
    
    def create_event_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(20)
        
        # 新建活动区域
        new_event_group = QGroupBox("新建活动")
        new_event_layout = QVBoxLayout(new_event_group)
        new_event_layout.setSpacing(15)
        
        # 第一行：活动名称
        name_layout = QHBoxLayout()
        name_label = QLabel("活动名称：")
        name_label.setFont(QFont("Microsoft YaHei", 12))
        name_layout.addWidget(name_label)
        
        self.event_name_input = QLineEdit()
        self.event_name_input.setPlaceholderText("请输入活动名称")
        self.event_name_input.setMinimumHeight(40)
        name_layout.addWidget(self.event_name_input)
        
        new_event_layout.addLayout(name_layout)
        
        # 第二行：活动描述
        desc_layout = QHBoxLayout()
        desc_label = QLabel("活动描述：")
        desc_label.setFont(QFont("Microsoft YaHei", 12))
        desc_layout.addWidget(desc_label)
        
        self.event_desc_input = QTextEdit()
        self.event_desc_input.setPlaceholderText("请输入活动描述（可选）")
        self.event_desc_input.setMaximumHeight(80)
        desc_layout.addWidget(self.event_desc_input)
        
        new_event_layout.addLayout(desc_layout)
        
        # 第三行：时间设置
        time_layout = QHBoxLayout()
        
        # 开始时间
        start_layout = QVBoxLayout()
        start_label = QLabel("开始时间：")
        start_label.setFont(QFont("Microsoft YaHei", 12))
        start_layout.addWidget(start_label)
        
        start_datetime_layout = QHBoxLayout()
        self.event_start_date = QDateEdit(QDate.currentDate())
        self.event_start_date.setCalendarPopup(True)
        self.event_start_date.setMinimumHeight(40)
        start_datetime_layout.addWidget(self.event_start_date)
        
        self.event_start_time = QTimeEdit(QTime(9, 0))
        self.event_start_time.setMinimumHeight(40)
        start_datetime_layout.addWidget(self.event_start_time)
        
        start_layout.addLayout(start_datetime_layout)
        time_layout.addLayout(start_layout)
        
        # 结束时间
        end_layout = QVBoxLayout()
        end_label = QLabel("结束时间：")
        end_label.setFont(QFont("Microsoft YaHei", 12))
        end_layout.addWidget(end_label)
        
        end_datetime_layout = QHBoxLayout()
        self.event_end_date = QDateEdit(QDate.currentDate().addDays(7))
        self.event_end_date.setCalendarPopup(True)
        self.event_end_date.setMinimumHeight(40)
        end_datetime_layout.addWidget(self.event_end_date)
        
        self.event_end_time = QTimeEdit(QTime(18, 0))
        self.event_end_time.setMinimumHeight(40)
        end_datetime_layout.addWidget(self.event_end_time)
        
        end_layout.addLayout(end_datetime_layout)
        time_layout.addLayout(end_layout)
        
        time_layout.addStretch()
        new_event_layout.addLayout(time_layout)
        
        # 创建按钮
        create_button = QPushButton("➕ 创建活动")
        create_button.setMinimumHeight(45)
        create_button.setStyleSheet(SUCCESS_BUTTON_STYLE)
        create_button.clicked.connect(self.create_event)
        new_event_layout.addWidget(create_button)
        
        layout.addWidget(new_event_group)
        
        # 活动列表
        list_group = QGroupBox("活动列表")
        list_layout = QVBoxLayout(list_group)
        
        # 活动操作按钮
        action_layout = QHBoxLayout()
        
        refresh_button = QPushButton("🔄 刷新列表")
        refresh_button.clicked.connect(self.refresh_events)
        action_layout.addWidget(refresh_button)
        
        start_event_button = QPushButton("▶️ 启动活动")
        start_event_button.setStyleSheet(SUCCESS_BUTTON_STYLE)
        start_event_button.clicked.connect(self.start_event)
        action_layout.addWidget(start_event_button)
        
        stop_event_button = QPushButton("⏹️ 停止活动")
        stop_event_button.setStyleSheet(DANGER_BUTTON_STYLE)
        stop_event_button.clicked.connect(self.stop_event)
        action_layout.addWidget(stop_event_button)
        
        delete_event_button = QPushButton("🗑️ 删除活动")
        delete_event_button.setStyleSheet(WARNING_BUTTON_STYLE)
        delete_event_button.clicked.connect(self.delete_event)
        action_layout.addWidget(delete_event_button)
        
        action_layout.addStretch()
        list_layout.addLayout(action_layout)
        
        # 活动表格
        self.events_table = QTableWidget()
        self.events_table.setColumnCount(6)
        self.events_table.setHorizontalHeaderLabels(["ID", "活动名称", "开始时间", "结束时间", "状态", "创建时间"])
        self.events_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.events_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.events_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.events_table.itemSelectionChanged.connect(self.on_event_selected)
        list_layout.addWidget(self.events_table)
        
        layout.addWidget(list_group)
        
        # 初始刷新
        self.refresh_events()
        
        return tab
    
    def create_prize_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(20)
        
        # 选择活动
        select_group = QGroupBox("选择活动")
        select_layout = QHBoxLayout(select_group)
        
        event_label = QLabel("选择活动：")
        event_label.setFont(QFont("Microsoft YaHei", 12))
        select_layout.addWidget(event_label)
        
        self.prize_event_combo = QComboBox()
        self.prize_event_combo.setMinimumWidth(400)
        self.prize_event_combo.setMinimumHeight(40)
        self.prize_event_combo.currentIndexChanged.connect(self.on_prize_event_changed)
        select_layout.addWidget(self.prize_event_combo)
        
        refresh_button = QPushButton("🔄 刷新活动")
        refresh_button.clicked.connect(self.refresh_prize_events)
        select_layout.addWidget(refresh_button)
        
        select_layout.addStretch()
        layout.addWidget(select_group)
        
        # 新建奖品
        new_prize_group = QGroupBox("新建奖品")
        new_prize_layout = QVBoxLayout(new_prize_group)
        new_prize_layout.setSpacing(15)
        
        # 第一行
        row1_layout = QHBoxLayout()
        
        # 奖项级别
        level_layout = QVBoxLayout()
        level_label = QLabel("奖项级别：")
        level_label.setFont(QFont("Microsoft YaHei", 12))
        level_layout.addWidget(level_label)
        
        self.prize_level_combo = QComboBox()
        self.prize_level_combo.addItems(["特等奖", "一等奖", "二等奖", "三等奖", "参与奖"])
        self.prize_level_combo.setMinimumHeight(40)
        level_layout.addWidget(self.prize_level_combo)
        
        row1_layout.addLayout(level_layout)
        
        # 奖品名称
        name_layout = QVBoxLayout()
        name_label = QLabel("奖品名称：")
        name_label.setFont(QFont("Microsoft YaHei", 12))
        name_layout.addWidget(name_label)
        
        self.prize_name_input = QLineEdit()
        self.prize_name_input.setPlaceholderText("请输入奖品名称")
        self.prize_name_input.setMinimumHeight(40)
        name_layout.addWidget(self.prize_name_input)
        
        row1_layout.addLayout(name_layout)
        
        # 数量
        qty_layout = QVBoxLayout()
        qty_label = QLabel("数量：")
        qty_label.setFont(QFont("Microsoft YaHei", 12))
        qty_layout.addWidget(qty_label)
        
        self.prize_qty_spin = QSpinBox()
        self.prize_qty_spin.setMinimum(1)
        self.prize_qty_spin.setMaximum(9999)
        self.prize_qty_spin.setValue(1)
        self.prize_qty_spin.setMinimumHeight(40)
        qty_layout.addWidget(self.prize_qty_spin)
        
        row1_layout.addLayout(qty_layout)
        
        new_prize_layout.addLayout(row1_layout)
        
        # 第二行：描述
        desc_layout = QHBoxLayout()
        desc_label = QLabel("奖品描述：")
        desc_label.setFont(QFont("Microsoft YaHei", 12))
        desc_layout.addWidget(desc_label)
        
        self.prize_desc_input = QLineEdit()
        self.prize_desc_input.setPlaceholderText("请输入奖品描述（可选）")
        self.prize_desc_input.setMinimumHeight(40)
        desc_layout.addWidget(self.prize_desc_input)
        
        new_prize_layout.addLayout(desc_layout)
        
        # 添加按钮
        add_button = QPushButton("➕ 添加奖品")
        add_button.setMinimumHeight(45)
        add_button.setStyleSheet(SUCCESS_BUTTON_STYLE)
        add_button.clicked.connect(self.add_prize)
        new_prize_layout.addWidget(add_button)
        
        layout.addWidget(new_prize_group)
        
        # 奖品列表
        list_group = QGroupBox("奖品列表")
        list_layout = QVBoxLayout(list_group)
        
        # 操作按钮
        action_layout = QHBoxLayout()
        
        refresh_prize_button = QPushButton("🔄 刷新奖品")
        refresh_prize_button.clicked.connect(self.refresh_prizes)
        action_layout.addWidget(refresh_prize_button)
        
        delete_prize_button = QPushButton("🗑️ 删除奖品")
        delete_prize_button.setStyleSheet(DANGER_BUTTON_STYLE)
        delete_prize_button.clicked.connect(self.delete_prize)
        action_layout.addWidget(delete_prize_button)
        
        action_layout.addStretch()
        list_layout.addLayout(action_layout)
        
        # 奖品表格
        self.prizes_table = QTableWidget()
        self.prizes_table.setColumnCount(6)
        self.prizes_table.setHorizontalHeaderLabels(["ID", "奖项", "奖品名称", "总数量", "已中数量", "剩余数量"])
        self.prizes_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.prizes_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.prizes_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        list_layout.addWidget(self.prizes_table)
        
        layout.addWidget(list_group)
        
        # 初始刷新
        self.refresh_prize_events()
        
        return tab
    
    def create_user_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(20)
        
        # 新建用户
        new_user_group = QGroupBox("新建用户")
        new_user_layout = QVBoxLayout(new_user_group)
        new_user_layout.setSpacing(15)
        
        row1_layout = QHBoxLayout()
        
        # 用户ID
        user_id_layout = QVBoxLayout()
        user_id_label = QLabel("用户ID：")
        user_id_label.setFont(QFont("Microsoft YaHei", 12))
        user_id_layout.addWidget(user_id_label)
        
        self.new_user_id_input = QLineEdit()
        self.new_user_id_input.setPlaceholderText("请输入用户ID")
        self.new_user_id_input.setMinimumHeight(40)
        user_id_layout.addWidget(self.new_user_id_input)
        
        row1_layout.addLayout(user_id_layout)
        
        # 姓名
        name_layout = QVBoxLayout()
        name_label = QLabel("姓名：")
        name_label.setFont(QFont("Microsoft YaHei", 12))
        name_layout.addWidget(name_label)
        
        self.new_user_name_input = QLineEdit()
        self.new_user_name_input.setPlaceholderText("请输入姓名")
        self.new_user_name_input.setMinimumHeight(40)
        name_layout.addWidget(self.new_user_name_input)
        
        row1_layout.addLayout(name_layout)
        
        # 电话
        phone_layout = QVBoxLayout()
        phone_label = QLabel("电话：")
        phone_label.setFont(QFont("Microsoft YaHei", 12))
        phone_layout.addWidget(phone_label)
        
        self.new_user_phone_input = QLineEdit()
        self.new_user_phone_input.setPlaceholderText("请输入电话（可选）")
        self.new_user_phone_input.setMinimumHeight(40)
        phone_layout.addWidget(self.new_user_phone_input)
        
        row1_layout.addLayout(phone_layout)
        
        # 部门
        dept_layout = QVBoxLayout()
        dept_label = QLabel("部门：")
        dept_label.setFont(QFont("Microsoft YaHei", 12))
        dept_layout.addWidget(dept_label)
        
        self.new_user_dept_input = QLineEdit()
        self.new_user_dept_input.setPlaceholderText("请输入部门（可选）")
        self.new_user_dept_input.setMinimumHeight(40)
        dept_layout.addWidget(self.new_user_dept_input)
        
        row1_layout.addLayout(dept_layout)
        
        new_user_layout.addLayout(row1_layout)
        
        # 添加按钮
        add_user_button = QPushButton("➕ 添加用户")
        add_user_button.setMinimumHeight(45)
        add_user_button.setStyleSheet(SUCCESS_BUTTON_STYLE)
        add_user_button.clicked.connect(self.add_user)
        new_user_layout.addWidget(add_user_button)
        
        layout.addWidget(new_user_group)
        
        # 用户列表
        list_group = QGroupBox("用户列表")
        list_layout = QVBoxLayout(list_group)
        
        # 操作按钮
        action_layout = QHBoxLayout()
        
        import_user_button = QPushButton("📥 批量导入用户")
        import_user_button.setMinimumHeight(40)
        import_user_button.setStyleSheet("""
            QPushButton {
                background-color: #67C23A;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #85ce61;
            }
            QPushButton:pressed {
                background-color: #5daf34;
            }
        """)
        import_user_button.clicked.connect(self.import_users)
        action_layout.addWidget(import_user_button)
        
        refresh_user_button = QPushButton("🔄 刷新列表")
        refresh_user_button.clicked.connect(self.refresh_users)
        action_layout.addWidget(refresh_user_button)
        
        action_layout.addStretch()
        list_layout.addLayout(action_layout)
        
        # 用户表格
        self.users_table = QTableWidget()
        self.users_table.setColumnCount(6)
        self.users_table.setHorizontalHeaderLabels(["ID", "用户ID", "姓名", "电话", "部门", "注册时间"])
        self.users_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.users_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.users_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        list_layout.addWidget(self.users_table)
        
        layout.addWidget(list_group)
        
        # 初始刷新
        self.refresh_users()
        
        return tab
    
    def create_record_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(20)
        
        # 筛选区域
        filter_group = QGroupBox("筛选条件")
        filter_layout = QHBoxLayout(filter_group)
        
        event_label = QLabel("选择活动：")
        event_label.setFont(QFont("Microsoft YaHei", 12))
        filter_layout.addWidget(event_label)
        
        self.record_event_combo = QComboBox()
        self.record_event_combo.addItem("全部活动", None)
        self.record_event_combo.setMinimumWidth(300)
        self.record_event_combo.setMinimumHeight(40)
        self.record_event_combo.currentIndexChanged.connect(self.refresh_records)
        filter_layout.addWidget(self.record_event_combo)
        
        refresh_button = QPushButton("🔄 刷新记录")
        refresh_button.clicked.connect(self.refresh_record_events)
        filter_layout.addWidget(refresh_button)
        
        filter_layout.addStretch()
        layout.addWidget(filter_group)
        
        # 统计信息
        stats_group = QGroupBox("统计信息")
        stats_layout = QHBoxLayout(stats_group)
        
        self.total_draws_label = QLabel("总抽奖次数：0")
        self.total_draws_label.setFont(QFont("Microsoft YaHei", 14, QFont.Weight.Bold))
        self.total_draws_label.setStyleSheet("color: #409EFF;")
        stats_layout.addWidget(self.total_draws_label)
        
        self.total_winners_label = QLabel("中奖人数：0")
        self.total_winners_label.setFont(QFont("Microsoft YaHei", 14, QFont.Weight.Bold))
        self.total_winners_label.setStyleSheet("color: #67C23A;")
        stats_layout.addWidget(self.total_winners_label)
        
        stats_layout.addStretch()
        layout.addWidget(stats_group)
        
        # 记录表格
        list_group = QGroupBox("抽奖记录")
        list_layout = QVBoxLayout(list_group)
        
        self.records_table = QTableWidget()
        self.records_table.setColumnCount(8)
        self.records_table.setHorizontalHeaderLabels([
            "ID", "活动名称", "用户ID", "用户姓名", "抽奖时间", "是否中奖", "奖品", "奖项"
        ])
        self.records_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.records_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.records_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        list_layout.addWidget(self.records_table)
        
        # 分页控件
        pagination_layout = QHBoxLayout()
        
        self.prev_page_button = QPushButton("上一页")
        self.prev_page_button.setMinimumHeight(35)
        self.prev_page_button.clicked.connect(self.prev_page)
        pagination_layout.addWidget(self.prev_page_button)
        
        self.page_info_label = QLabel("第 1 页 / 共 1 页")
        self.page_info_label.setFont(QFont("Microsoft YaHei", 12))
        pagination_layout.addWidget(self.page_info_label)
        
        self.next_page_button = QPushButton("下一页")
        self.next_page_button.setMinimumHeight(35)
        self.next_page_button.clicked.connect(self.next_page)
        pagination_layout.addWidget(self.next_page_button)
        
        pagination_layout.addSpacing(20)
        
        page_size_label = QLabel("每页显示：")
        page_size_label.setFont(QFont("Microsoft YaHei", 12))
        pagination_layout.addWidget(page_size_label)
        
        self.page_size_combo = QComboBox()
        self.page_size_combo.addItems(["20", "30", "40", "50"])
        self.page_size_combo.setCurrentText("30")
        self.page_size_combo.setMinimumWidth(80)
        self.page_size_combo.setMinimumHeight(35)
        self.page_size_combo.currentIndexChanged.connect(self.on_page_size_changed)
        pagination_layout.addWidget(self.page_size_combo)
        
        pagination_layout.addStretch()
        
        list_layout.addLayout(pagination_layout)
        
        layout.addWidget(list_group)
        
        # 初始化分页变量
        self.current_page = 1
        self.total_pages = 1
        
        # 初始刷新
        self.refresh_record_events()
        
        return tab
    
    def create_export_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(30)
        
        # 标题
        title_label = QLabel("💾 数据导出")
        title_label.setStyleSheet(TITLE_LABEL_STYLE)
        title_label.setFont(QFont("Microsoft YaHei", 24, QFont.Weight.Bold))
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_label)
        
        layout.addStretch()
        
        # 导出选项
        export_group = QGroupBox("导出选项")
        export_layout = QVBoxLayout(export_group)
        export_layout.setSpacing(20)
        
        # 选择活动
        event_layout = QHBoxLayout()
        event_label = QLabel("选择活动：")
        event_label.setFont(QFont("Microsoft YaHei", 14))
        event_layout.addWidget(event_label)
        
        self.export_event_combo = QComboBox()
        self.export_event_combo.addItem("全部活动", None)
        self.export_event_combo.setMinimumWidth(400)
        self.export_event_combo.setMinimumHeight(45)
        self.export_event_combo.setFont(QFont("Microsoft YaHei", 14))
        event_layout.addWidget(self.export_event_combo)
        
        refresh_button = QPushButton("🔄 刷新")
        refresh_button.setMinimumHeight(45)
        refresh_button.clicked.connect(self.refresh_export_events)
        event_layout.addWidget(refresh_button)
        
        event_layout.addStretch()
        export_layout.addLayout(event_layout)
        
        # 导出格式
        format_layout = QHBoxLayout()
        format_label = QLabel("导出格式：")
        format_label.setFont(QFont("Microsoft YaHei", 14))
        format_layout.addWidget(format_label)
        
        self.export_format_combo = QComboBox()
        self.export_format_combo.addItems(["Excel (.xlsx)", "CSV (.csv)"])
        self.export_format_combo.setMinimumWidth(200)
        self.export_format_combo.setMinimumHeight(45)
        self.export_format_combo.setFont(QFont("Microsoft YaHei", 14))
        format_layout.addWidget(self.export_format_combo)
        
        format_layout.addStretch()
        export_layout.addLayout(format_layout)
        
        layout.addWidget(export_group)
        
        # 导出按钮
        button_layout = QHBoxLayout()
        button_layout.setSpacing(30)
        
        export_records_button = QPushButton("📊 导出抽奖记录")
        export_records_button.setMinimumSize(250, 70)
        export_records_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #4facfe, stop:1 #00f2fe);
                color: white;
                border: none;
                border-radius: 15px;
                padding: 15px 30px;
                font-size: 18px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #6bb9ff, stop:1 #33f5fe);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #3d9be6, stop:1 #00d4e0);
            }
        """)
        export_records_button.clicked.connect(self.export_records)
        button_layout.addWidget(export_records_button)
        
        export_users_button = QPushButton("👥 导出用户数据")
        export_users_button.setMinimumSize(250, 70)
        export_users_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #f093fb, stop:1 #f5576c);
                color: white;
                border: none;
                border-radius: 15px;
                padding: 15px 30px;
                font-size: 18px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #f4a8ff, stop:1 #f76b7a);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #d87de6, stop:1 #e04b5a);
            }
        """)
        export_users_button.clicked.connect(self.export_users)
        button_layout.addWidget(export_users_button)
        
        layout.addLayout(button_layout)
        
        layout.addStretch()
        
        # 初始刷新
        self.refresh_export_events()
        
        return tab
    
    # ==================== 活动管理方法 ====================
    def refresh_events(self):
        events = db.get_all_events()
        
        # 状态映射
        status_labels = {
            'active': '进行中',
            'upcoming': '即将开始',
            'ended': '已结束',
            'pending': '待开始'
        }
        
        self.events_table.setRowCount(len(events))
        
        for i, event in enumerate(events):
            # 计算显示状态
            display_status = db.get_event_display_status(event)
            status_label = status_labels.get(display_status, event['status'])
            
            self.events_table.setItem(i, 0, QTableWidgetItem(str(event['id'])))
            self.events_table.setItem(i, 1, QTableWidgetItem(event['name']))
            self.events_table.setItem(i, 2, QTableWidgetItem(event['start_time']))
            self.events_table.setItem(i, 3, QTableWidgetItem(event['end_time']))
            self.events_table.setItem(i, 4, QTableWidgetItem(status_label))
            self.events_table.setItem(i, 5, QTableWidgetItem(event['created_at']))
        
        # 设置表格样式
        for i in range(self.events_table.rowCount()):
            for j in range(self.events_table.columnCount()):
                item = self.events_table.item(i, j)
                if item:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
    
    def create_event(self):
        name = self.event_name_input.text().strip()
        description = self.event_desc_input.toPlainText().strip()
        
        if not name:
            QMessageBox.warning(self, "提示", "请输入活动名称！")
            return
        
        # 获取开始时间
        start_date = self.event_start_date.date().toString("yyyy-MM-dd")
        start_time = self.event_start_time.time().toString("HH:mm:ss")
        start_datetime = f"{start_date} {start_time}"
        
        # 获取结束时间
        end_date = self.event_end_date.date().toString("yyyy-MM-dd")
        end_time = self.event_end_time.time().toString("HH:mm:ss")
        end_datetime = f"{end_date} {end_time}"
        
        # 验证时间
        if start_datetime >= end_datetime:
            QMessageBox.warning(self, "提示", "结束时间必须晚于开始时间！")
            return
        
        # 创建活动
        event_id = db.add_event(name, description, start_datetime, end_datetime)
        
        if event_id:
            QMessageBox.information(self, "成功", f"活动创建成功！活动ID：{event_id}")
            # 清空输入
            self.event_name_input.clear()
            self.event_desc_input.clear()
            # 刷新列表
            self.refresh_events()
            self.refresh_prize_events()
            self.refresh_record_events()
            self.refresh_export_events()
        else:
            QMessageBox.critical(self, "错误", "活动创建失败，请重试！")
    
    def on_event_selected(self):
        selected_rows = self.events_table.selectedItems()
        if selected_rows:
            row = selected_rows[0].row()
            event_id_item = self.events_table.item(row, 0)
            if event_id_item:
                self.current_event = int(event_id_item.text())
    
    def start_event(self):
        if not self.current_event:
            QMessageBox.warning(self, "提示", "请先选择一个活动！")
            return
        
        if db.update_event_status(self.current_event, 'active'):
            QMessageBox.information(self, "成功", "活动已启动！\n\n提示：活动启动后，用户端才能看到并参与该活动。")
            self.refresh_events()
            self.refresh_prize_events()
            self.refresh_record_events()
            self.refresh_export_events()
        else:
            QMessageBox.critical(self, "错误", "启动活动失败！")
    
    def stop_event(self):
        if not self.current_event:
            QMessageBox.warning(self, "提示", "请先选择一个活动！")
            return
        
        if db.update_event_status(self.current_event, 'ended'):
            QMessageBox.information(self, "成功", "活动已停止！")
            self.refresh_events()
            self.refresh_prize_events()
            self.refresh_record_events()
            self.refresh_export_events()
        else:
            QMessageBox.critical(self, "错误", "停止活动失败！")
    
    def delete_event(self):
        if not self.current_event:
            QMessageBox.warning(self, "提示", "请先选择一个活动！")
            return
        
        reply = QMessageBox.question(
            self, "确认删除",
            "确定要删除该活动吗？\n注意：删除后无法恢复！",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            # 这里需要实现删除功能，暂时先提示
            QMessageBox.information(self, "提示", "删除功能需要谨慎实现，建议先停止活动")
    
    # ==================== 奖品管理方法 ====================
    def refresh_prize_events(self):
        self.prize_event_combo.clear()
        
        events = db.get_all_events()
        
        for event in events:
            self.prize_event_combo.addItem(f"{event['name']} ({event['status']})", event['id'])
        
        if events:
            self.prize_event_combo.setCurrentIndex(0)
    
    def on_prize_event_changed(self, index):
        self.refresh_prizes()
    
    def refresh_prizes(self):
        event_id = self.prize_event_combo.currentData()
        
        if event_id is None:
            self.prizes_table.setRowCount(0)
            return
        
        prizes = db.get_prizes_by_event(event_id)
        
        self.prizes_table.setRowCount(len(prizes))
        
        for i, prize in enumerate(prizes):
            self.prizes_table.setItem(i, 0, QTableWidgetItem(str(prize['id'])))
            self.prizes_table.setItem(i, 1, QTableWidgetItem(prize['level']))
            self.prizes_table.setItem(i, 2, QTableWidgetItem(prize['name']))
            self.prizes_table.setItem(i, 3, QTableWidgetItem(str(prize['quantity'])))
            self.prizes_table.setItem(i, 4, QTableWidgetItem(str(prize['won_quantity'])))
            remaining = prize['quantity'] - prize['won_quantity']
            self.prizes_table.setItem(i, 5, QTableWidgetItem(str(remaining)))
        
        # 设置表格样式
        for i in range(self.prizes_table.rowCount()):
            for j in range(self.prizes_table.columnCount()):
                item = self.prizes_table.item(i, j)
                if item:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
    
    def add_prize(self):
        event_id = self.prize_event_combo.currentData()
        
        if event_id is None:
            QMessageBox.warning(self, "提示", "请先选择一个活动！")
            return
        
        name = self.prize_name_input.text().strip()
        level = self.prize_level_combo.currentText()
        quantity = self.prize_qty_spin.value()
        description = self.prize_desc_input.text().strip()
        
        if not name:
            QMessageBox.warning(self, "提示", "请输入奖品名称！")
            return
        
        prize_id = db.add_prize(event_id, name, level, quantity, description)
        
        if prize_id:
            QMessageBox.information(self, "成功", f"奖品添加成功！")
            # 清空输入
            self.prize_name_input.clear()
            self.prize_desc_input.clear()
            self.prize_qty_spin.setValue(1)
            # 刷新列表
            self.refresh_prizes()
        else:
            QMessageBox.critical(self, "错误", "奖品添加失败，请重试！")
    
    def delete_prize(self):
        selected_rows = self.prizes_table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, "提示", "请先选择要删除的奖品！")
            return
        
        reply = QMessageBox.question(
            self, "确认删除",
            "确定要删除该奖品吗？\n注意：删除后无法恢复！",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            QMessageBox.information(self, "提示", "删除功能需要谨慎实现")
    
    # ==================== 用户管理方法 ====================
    def refresh_users(self):
        users = db.get_all_users()
        
        self.users_table.setRowCount(len(users))
        
        for i, user in enumerate(users):
            self.users_table.setItem(i, 0, QTableWidgetItem(str(user['id'])))
            self.users_table.setItem(i, 1, QTableWidgetItem(user['user_id']))
            self.users_table.setItem(i, 2, QTableWidgetItem(user['name']))
            self.users_table.setItem(i, 3, QTableWidgetItem(user.get('phone', '')))
            self.users_table.setItem(i, 4, QTableWidgetItem(user.get('department', '')))
            self.users_table.setItem(i, 5, QTableWidgetItem(user.get('created_at', '')))
        
        # 设置表格样式
        for i in range(self.users_table.rowCount()):
            for j in range(self.users_table.columnCount()):
                item = self.users_table.item(i, j)
                if item:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
    
    def add_user(self):
        user_id = self.new_user_id_input.text().strip()
        name = self.new_user_name_input.text().strip()
        phone = self.new_user_phone_input.text().strip()
        department = self.new_user_dept_input.text().strip()
        
        if not user_id or not name:
            QMessageBox.warning(self, "提示", "请输入用户ID和姓名！")
            return
        
        if db.add_user(user_id, name, phone, department):
            QMessageBox.information(self, "成功", "用户添加成功！")
            # 清空输入
            self.new_user_id_input.clear()
            self.new_user_name_input.clear()
            self.new_user_phone_input.clear()
            self.new_user_dept_input.clear()
            # 刷新列表
            self.refresh_users()
        else:
            QMessageBox.critical(self, "错误", "用户ID已存在！")
    
    def import_users(self):
        """批量导入用户"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择文件", "",
            "Excel/CSV 文件 (*.xlsx *.xls *.csv);;Excel 文件 (*.xlsx *.xls);;CSV 文件 (*.csv)"
        )
        
        if not file_path:
            return
        
        # 导入用户数据
        users, errors = import_users_from_file(file_path)
        
        if errors and not users:
            # 只有错误，没有成功导入的用户
            error_msg = "\n".join(errors[:10])
            if len(errors) > 10:
                error_msg += f"\n... 还有 {len(errors) - 10} 个错误"
            QMessageBox.critical(self, "导入失败", f"导入文件时出错：\n{error_msg}")
            return
        
        # 处理导入
        success_count = 0
        duplicate_count = 0
        new_errors = []
        
        for user in users:
            if db.add_user(
                user['user_id'],
                user['name'],
                user.get('phone', ''),
                user.get('department', '')
            ):
                success_count += 1
            else:
                duplicate_count += 1
        
        # 显示结果
        result_msg = f"导入完成！\n\n"
        result_msg += f"成功导入：{success_count} 个用户\n"
        if duplicate_count > 0:
            result_msg += f"用户ID已存在（跳过）：{duplicate_count} 个\n"
        if errors:
            result_msg += f"数据错误（跳过）：{len(errors)} 行\n"
        
        if errors:
            result_msg += f"\n错误详情（前10条）：\n"
            result_msg += "\n".join(errors[:10])
            if len(errors) > 10:
                result_msg += f"\n... 还有 {len(errors) - 10} 个错误"
        
        if success_count > 0:
            QMessageBox.information(self, "导入成功", result_msg)
            self.refresh_users()
        else:
            QMessageBox.warning(self, "导入完成", result_msg)
    
    # ==================== 抽奖记录方法 ====================
    def refresh_record_events(self):
        self.record_event_combo.clear()
        self.record_event_combo.addItem("全部活动", None)
        
        events = db.get_all_events()
        
        for event in events:
            self.record_event_combo.addItem(f"{event['name']}", event['id'])
        
        self.refresh_records()
    
    def refresh_records(self):
        event_id = self.record_event_combo.currentData()
        page_size = int(self.page_size_combo.currentText())
        
        # 使用分页查询
        records, self.total_pages = db.get_lottery_records_paginated(
            event_id, self.current_page, page_size
        )
        
        # 获取总数用于统计
        total_count = db.get_lottery_records_count(event_id)
        
        self.records_table.setRowCount(len(records))
        
        # 更新统计
        total_draws = total_count
        total_winners = 0
        if total_count > 0:
            all_records = db.get_lottery_records(event_id)
            total_winners = sum(1 for r in all_records if r.get('is_winner'))
        
        self.total_draws_label.setText(f"总抽奖次数：{total_draws}")
        self.total_winners_label.setText(f"中奖人数：{total_winners}")
        
        for i, record in enumerate(records):
            self.records_table.setItem(i, 0, QTableWidgetItem(str(record['id'])))
            self.records_table.setItem(i, 1, QTableWidgetItem(record.get('event_name', '')))
            self.records_table.setItem(i, 2, QTableWidgetItem(record.get('user_id', '')))
            self.records_table.setItem(i, 3, QTableWidgetItem(record.get('user_name', '')))
            self.records_table.setItem(i, 4, QTableWidgetItem(record.get('draw_time', '')))
            is_winner = "是" if record.get('is_winner') else "否"
            self.records_table.setItem(i, 5, QTableWidgetItem(is_winner))
            self.records_table.setItem(i, 6, QTableWidgetItem(record.get('prize_name', '')))
            self.records_table.setItem(i, 7, QTableWidgetItem(record.get('level', '')))
        
        # 设置表格样式
        for i in range(self.records_table.rowCount()):
            for j in range(self.records_table.columnCount()):
                item = self.records_table.item(i, j)
                if item:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # 更新分页信息
        self.update_pagination_info()
    
    def update_pagination_info(self):
        """更新分页信息显示"""
        self.page_info_label.setText(f"第 {self.current_page} 页 / 共 {self.total_pages} 页")
        
        # 更新按钮状态
        self.prev_page_button.setEnabled(self.current_page > 1)
        self.next_page_button.setEnabled(self.current_page < self.total_pages)
    
    def prev_page(self):
        """上一页"""
        if self.current_page > 1:
            self.current_page -= 1
            self.refresh_records()
    
    def next_page(self):
        """下一页"""
        if self.current_page < self.total_pages:
            self.current_page += 1
            self.refresh_records()
    
    def on_page_size_changed(self):
        """每页显示数量改变"""
        self.current_page = 1
        self.refresh_records()
    
    # ==================== 数据导出方法 ====================
    def refresh_export_events(self):
        self.export_event_combo.clear()
        self.export_event_combo.addItem("全部活动", None)
        
        events = db.get_all_events()
        
        for event in events:
            self.export_event_combo.addItem(f"{event['name']}", event['id'])
    
    def export_records(self):
        event_id = self.export_event_combo.currentData()
        export_format = self.export_format_combo.currentText()
        
        # 选择保存路径
        if "Excel" in export_format:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "保存文件", f"抽奖记录_{datetime.now().strftime('%Y%m%d%H%M%S')}.xlsx",
                "Excel文件 (*.xlsx)"
            )
        else:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "保存文件", f"抽奖记录_{datetime.now().strftime('%Y%m%d%H%M%S')}.csv",
                "CSV文件 (*.csv)"
            )
        
        if not file_path:
            return
        
        # 获取数据
        records = db.get_lottery_records(event_id)
        
        if not records:
            QMessageBox.warning(self, "提示", "没有可导出的数据！")
            return
        
        # 准备导出数据
        export_data = []
        headers = ["ID", "活动名称", "用户ID", "用户姓名", "抽奖时间", "是否中奖", "奖品", "奖项"]
        
        for record in records:
            export_data.append([
                record['id'],
                record.get('event_name', ''),
                record.get('user_id', ''),
                record.get('user_name', ''),
                record.get('draw_time', ''),
                "是" if record.get('is_winner') else "否",
                record.get('prize_name', ''),
                record.get('level', '')
            ])
        
        # 导出
        try:
            if "Excel" in export_format:
                export_to_excel(export_data, headers, file_path)
            else:
                export_to_csv(export_data, headers, file_path)
            
            QMessageBox.information(self, "成功", f"数据已成功导出到：\n{file_path}")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"导出失败：{str(e)}")
    
    def export_users(self):
        export_format = self.export_format_combo.currentText()
        
        # 选择保存路径
        if "Excel" in export_format:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "保存文件", f"用户数据_{datetime.now().strftime('%Y%m%d%H%M%S')}.xlsx",
                "Excel文件 (*.xlsx)"
            )
        else:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "保存文件", f"用户数据_{datetime.now().strftime('%Y%m%d%H%M%S')}.csv",
                "CSV文件 (*.csv)"
            )
        
        if not file_path:
            return
        
        # 获取数据
        users = db.get_all_users()
        
        if not users:
            QMessageBox.warning(self, "提示", "没有可导出的用户数据！")
            return
        
        # 准备导出数据
        export_data = []
        headers = ["ID", "用户ID", "姓名", "电话", "部门", "注册时间"]
        
        for user in users:
            export_data.append([
                user['id'],
                user['user_id'],
                user['name'],
                user.get('phone', ''),
                user.get('department', ''),
                user.get('created_at', '')
            ])
        
        # 导出
        try:
            if "Excel" in export_format:
                export_to_excel(export_data, headers, file_path)
            else:
                export_to_csv(export_data, headers, file_path)
            
            QMessageBox.information(self, "成功", f"数据已成功导出到：\n{file_path}")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"导出失败：{str(e)}")
    
    def go_back(self):
        self.close()
        self.go_back_signal.emit()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # 测试数据
    test_admin = {"id": 1, "username": "admin", "name": "系统管理员"}
    
    window = AdminWindow(test_admin)
    window.show()
    sys.exit(app.exec())
