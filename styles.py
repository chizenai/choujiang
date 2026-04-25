# 现代风格样式定义

# 主窗口样式
MAIN_WINDOW_STYLE = """
QMainWindow {
    background-color: #f5f7fa;
}

QWidget {
    font-family: "Microsoft YaHei", "Segoe UI", Arial, sans-serif;
    font-size: 14px;
}

QPushButton {
    background-color: #409EFF;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 10px 20px;
    font-size: 14px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #66b1ff;
}

QPushButton:pressed {
    background-color: #3a8ee6;
}

QPushButton:disabled {
    background-color: #c0c4cc;
    color: #909399;
}

QLineEdit {
    padding: 10px;
    border: 2px solid #dcdfe6;
    border-radius: 6px;
    background-color: white;
    font-size: 14px;
}

QLineEdit:focus {
    border-color: #409EFF;
}

QComboBox {
    padding: 8px;
    border: 2px solid #dcdfe6;
    border-radius: 6px;
    background-color: white;
    font-size: 14px;
    padding-right: 20px;
}

QComboBox:focus {
    border-color: #409EFF;
}

QComboBox::drop-down {
    border: none;
    width: 30px;
}

QComboBox::down-arrow {
    image: none;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid #606266;
    margin-right: 10px;
}

QLabel {
    color: #303133;
    font-size: 14px;
}

QGroupBox {
    border: 2px solid #e4e7ed;
    border-radius: 8px;
    margin-top: 16px;
    padding-top: 10px;
    font-weight: bold;
    color: #303133;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 15px;
    padding: 0 8px;
}

QTableWidget {
    border: 2px solid #e4e7ed;
    border-radius: 8px;
    background-color: white;
    gridline-color: #e4e7ed;
}

QTableWidget::item {
    padding: 8px;
    border-bottom: 1px solid #e4e7ed;
}

QTableWidget::item:selected {
    background-color: #ecf5ff;
    color: #409EFF;
}

QHeaderView::section {
    background-color: #f5f7fa;
    color: #303133;
    font-weight: bold;
    padding: 10px;
    border: none;
    border-bottom: 2px solid #e4e7ed;
}

QScrollBar:vertical {
    border: none;
    background-color: #f5f7fa;
    width: 10px;
    border-radius: 5px;
}

QScrollBar::handle:vertical {
    background-color: #c0c4cc;
    border-radius: 5px;
    min-height: 20px;
}

QScrollBar::handle:vertical:hover {
    background-color: #909399;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    border: none;
    background-color: #f5f7fa;
    height: 10px;
    border-radius: 5px;
}

QScrollBar::handle:horizontal {
    background-color: #c0c4cc;
    border-radius: 5px;
    min-width: 20px;
}

QScrollBar::handle:horizontal:hover {
    background-color: #909399;
}

QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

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
    padding: 10px 20px;
    margin-right: 2px;
}

QTabBar::tab:selected {
    background-color: white;
    color: #409EFF;
    border-bottom: 2px solid #409EFF;
}

QTabBar::tab:hover {
    background-color: #ecf5ff;
}

QDateEdit, QTimeEdit {
    padding: 8px;
    border: 2px solid #dcdfe6;
    border-radius: 6px;
    background-color: white;
    font-size: 14px;
}

QDateEdit:focus, QTimeEdit:focus {
    border-color: #409EFF;
}

QSpinBox, QDoubleSpinBox {
    padding: 8px;
    border: 2px solid #dcdfe6;
    border-radius: 6px;
    background-color: white;
    font-size: 14px;
}

QSpinBox:focus, QDoubleSpinBox:focus {
    border-color: #409EFF;
}

QTextEdit {
    border: 2px solid #dcdfe6;
    border-radius: 6px;
    background-color: white;
    font-size: 14px;
}

QTextEdit:focus {
    border-color: #409EFF;
}

QMessageBox {
    background-color: white;
}

QMessageBox QLabel {
    color: #303133;
    font-size: 14px;
}

QMessageBox QPushButton {
    min-width: 80px;
}
"""

# 成功按钮样式
SUCCESS_BUTTON_STYLE = """
QPushButton {
    background-color: #67C23A;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 10px 20px;
    font-size: 14px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #85ce61;
}

QPushButton:pressed {
    background-color: #5daf34;
}
"""

# 警告按钮样式
WARNING_BUTTON_STYLE = """
QPushButton {
    background-color: #E6A23C;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 10px 20px;
    font-size: 14px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #ebb563;
}

QPushButton:pressed {
    background-color: #cf9236;
}
"""

# 危险按钮样式
DANGER_BUTTON_STYLE = """
QPushButton {
    background-color: #F56C6C;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 10px 20px;
    font-size: 14px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #f78989;
}

QPushButton:pressed {
    background-color: #dd6161;
}
"""

# 大按钮样式
LARGE_BUTTON_STYLE = """
QPushButton {
    background-color: #409EFF;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 15px 30px;
    font-size: 18px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #66b1ff;
}

QPushButton:pressed {
    background-color: #3a8ee6;
}

QPushButton:disabled {
    background-color: #c0c4cc;
    color: #909399;
}
"""

# 标题标签样式
TITLE_LABEL_STYLE = """
QLabel {
    color: #303133;
    font-size: 24px;
    font-weight: bold;
}
"""

# 副标题标签样式
SUBTITLE_LABEL_STYLE = """
QLabel {
    color: #606266;
    font-size: 16px;
}
"""

# 强调标签样式
EMPHASIS_LABEL_STYLE = """
QLabel {
    color: #409EFF;
    font-size: 18px;
    font-weight: bold;
}
"""

# 成功标签样式
SUCCESS_LABEL_STYLE = """
QLabel {
    color: #67C23A;
    font-size: 18px;
    font-weight: bold;
}
"""

# 警告标签样式
WARNING_LABEL_STYLE = """
QLabel {
    color: #E6A23C;
    font-size: 18px;
    font-weight: bold;
}
"""

# 输入框提示样式
PLACEHOLDER_STYLE = """
QLineEdit {
    color: #909399;
}
"""

# 卡片样式
CARD_STYLE = """
QWidget {
    background-color: white;
    border: 2px solid #e4e7ed;
    border-radius: 12px;
}
"""

# 抽奖按钮特殊样式
LOTTERY_BUTTON_STYLE = """
QPushButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #ff6b6b, stop:0.5 #feca57, stop:1 #48dbfb);
    color: white;
    border: none;
    border-radius: 15px;
    padding: 20px 40px;
    font-size: 24px;
    font-weight: bold;
}

QPushButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #ff8787, stop:0.5 #ffd93d, stop:1 #74c0fc);
}

QPushButton:pressed {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #fa5252, stop:0.5 #fab005, stop:1 #228be6);
}

QPushButton:disabled {
    background-color: #c0c4cc;
    color: #909399;
}
"""

# 中奖恭喜界面样式
CONGRATULATION_STYLE = """
QWidget {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #667eea, stop:1 #764ba2);
}
"""

# 动画样式
ANIMATION_STYLE = """
QWidget {
    background-color: transparent;
}
"""
