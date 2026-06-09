from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from db_config import COLORS

class MessagesWindow(QMainWindow):
    def __init__(self, db, user_id):
        super().__init__()
        self.db = db
        self.user_id = user_id
        self.current_chat_user = None
        self.setWindowTitle("Messages")
        self.setGeometry(200, 200, 1000, 650)
        self.setMinimumSize(800, 500)
        self.setStyleSheet(f"background-color: {COLORS['background']};")
        
        self.setup_ui()
        self.load_conversations()
    
    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(10, 10, 10, 10)
        
        # Left Panel - Conversations
        left_panel = QWidget()
        left_panel.setStyleSheet(f"""
            QWidget {{
                background-color: {COLORS['card']};
                border-radius: 10px;
            }}
        """)
        left_panel.setFixedWidth(300)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setSpacing(10)
        left_layout.setContentsMargins(10, 10, 10, 10)
        
        conv_title = QLabel("💬 CONVERSATIONS")
        conv_title.setFont(QFont("Arial", 16, QFont.Bold))
        conv_title.setStyleSheet(f"color: {COLORS['primary']};")
        conv_title.setAlignment(Qt.AlignCenter)
        left_layout.addWidget(conv_title)
        
        new_msg_btn = QPushButton("+ New Message")
        new_msg_btn.setFont(QFont("Arial", 12, QFont.Bold))
        new_msg_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['primary']};
                color: white;
                padding: 8px;
                border-radius: 8px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
            }}
        """)
        new_msg_btn.clicked.connect(self.new_message_dialog)
        left_layout.addWidget(new_msg_btn)
        
        self.conv_list = QListWidget()
        self.conv_list.setStyleSheet(f"""
            QListWidget {{
                background-color: white;
                border: none;
                border-radius: 8px;
                padding: 5px;
            }}
            QListWidget::item {{
                padding: 10px;
                border-bottom: 1px solid #ddd;
            }}
            QListWidget::item:selected {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
            }}
        """)
        self.conv_list.itemClicked.connect(self.on_conversation_selected)
        left_layout.addWidget(self.conv_list)
        
        main_layout.addWidget(left_panel)
        
        # Right Panel - Chat Area
        right_panel = QWidget()
        right_panel.setStyleSheet(f"""
            QWidget {{
                background-color: {COLORS['card']};
                border-radius: 10px;
            }}
        """)
        right_layout = QVBoxLayout(right_panel)
        right_layout.setSpacing(10)
        right_layout.setContentsMargins(10, 10, 10, 10)
        
        # Chat Header
        self.chat_header = QFrame()
        self.chat_header.setStyleSheet(f"""
            QFrame {{
                background-color: {COLORS['primary']};
                border-radius: 8px;
                min-height: 50px;
            }}
        """)
        chat_header_layout = QHBoxLayout(self.chat_header)
        
        self.chat_with_label = QLabel("Select a conversation")
        self.chat_with_label.setFont(QFont("Arial", 14, QFont.Bold))
        self.chat_with_label.setStyleSheet(f"color: white;")
        chat_header_layout.addWidget(self.chat_with_label)
        
        chat_header_layout.addStretch()
        
        right_layout.addWidget(self.chat_header)
        
        # Messages Area - Using QListWidget for better HTML rendering
        self.messages_area = QListWidget()
        self.messages_area.setStyleSheet(f"""
            QListWidget {{
                background-color: white;
                border-radius: 8px;
                padding: 10px;
            }}
            QListWidget::item {{
                background-color: transparent;
                margin: 5px;
                padding: 5px;
            }}
        """)
        right_layout.addWidget(self.messages_area)
        
        # Message Input Area
        input_widget = QWidget()
        input_widget.setStyleSheet(f"""
            QWidget {{
                background-color: white;
                border-radius: 8px;
            }}
        """)
        input_layout = QHBoxLayout(input_widget)
        input_layout.setSpacing(10)
        input_layout.setContentsMargins(10, 10, 10, 10)
        
        self.message_input = QTextEdit()
        self.message_input.setPlaceholderText("Type your message here...")
        self.message_input.setMaximumHeight(80)
        self.message_input.setStyleSheet(f"""
            QTextEdit {{
                border: 1px solid {COLORS['secondary']};
                border-radius: 8px;
                padding: 8px;
            }}
        """)
        input_layout.addWidget(self.message_input)
        
        send_btn = QPushButton("Send")
        send_btn.setFont(QFont("Arial", 12, QFont.Bold))
        send_btn.setFixedWidth(80)
        send_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {COLORS['accent']};
                color: {COLORS['primary']};
                padding: 8px;
                border-radius: 8px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['secondary']};
                color: white;
            }}
        """)
        send_btn.clicked.connect(self.send_message)
        input_layout.addWidget(send_btn)
        
        right_layout.addWidget(input_widget)
        
        main_layout.addWidget(right_panel)
    
    def load_conversations(self):
        self.conv_list.clear()
        conversations = self.db.get_conversations(self.user_id)
        
        if not conversations:
            self.conv_list.addItem("No conversations yet. Click 'New Message' to start.")
            return
        
        for conv in conversations:
            other_user_id = conv.get('other_user_id')
            other_user_name = conv.get('other_user_name', 'Unknown')
            last_message = conv.get('last_message', 'No messages')
            
            if len(last_message) > 40:
                last_message = last_message[:40] + "..."
            
            text = f"{other_user_name}\n{last_message}"
            item = QListWidgetItem(text)
            item.setData(Qt.UserRole, other_user_id)
            self.conv_list.addItem(item)
    
    def on_conversation_selected(self, item):
        other_user_id = item.data(Qt.UserRole)
        self.current_chat_user = other_user_id
        
        user = self.db.get_user_by_id(other_user_id)
        if user:
            self.chat_with_label.setText(f"Chat with {user['name']}")
        
        self.load_messages(other_user_id)
    
    def load_messages(self, other_user_id):
        self.messages_area.clear()
        messages = self.db.get_messages_between(self.user_id, other_user_id)
        
        if not messages:
            item = QListWidgetItem("No messages yet. Send a message to start the conversation!")
            item.setTextAlignment(Qt.AlignCenter)
            self.messages_area.addItem(item)
            return
        
        for msg in messages:
            is_sender = msg['sender_id'] == self.user_id
            sender_name = "You" if is_sender else msg.get('sender_name', 'User')
            message_text = msg.get('message_text', msg.get('message', ''))
            
            # Format the time
            sent_at = msg.get('sent_at', '')
            if hasattr(sent_at, 'strftime'):
                time_str = sent_at.strftime("%I:%M %p")
            else:
                time_str = str(sent_at)[:16] if sent_at else ''
            
            # Create HTML formatted message
            if is_sender:
                html_message = f"""
                <div style='text-align: right; margin: 10px;'>
                    <div style='display: inline-block; max-width: 70%; background-color: {COLORS['accent']}; 
                        border-radius: 15px; padding: 10px; text-align: left;'>
                        <b style='color: {COLORS['primary']};'>{sender_name}</b><br>
                        <span style='color: {COLORS['primary']}; font-size: 13px;'>{message_text}</span><br>
                        <span style='color: #666; font-size: 10px;'>{time_str}</span>
                    </div>
                </div>
                """
            else:
                html_message = f"""
                <div style='text-align: left; margin: 10px;'>
                    <div style='display: inline-block; max-width: 70%; background-color: #f0f0f0; 
                        border-radius: 15px; padding: 10px; text-align: left;'>
                        <b style='color: {COLORS['primary']};'>{sender_name}</b><br>
                        <span style='color: #333; font-size: 13px;'>{message_text}</span><br>
                        <span style='color: #666; font-size: 10px;'>{time_str}</span>
                    </div>
                </div>
                """
            
            item = QListWidgetItem()
            item.setSizeHint(QSize(500, 80))
            self.messages_area.addItem(item)
            
            # Create a widget to hold the HTML
            message_widget = QLabel()
            message_widget.setText(html_message)
            message_widget.setWordWrap(True)
            message_widget.setTextFormat(Qt.RichText)
            message_widget.setStyleSheet("background-color: transparent;")
            
            self.messages_area.setItemWidget(item, message_widget)
        
        # Scroll to bottom
        self.messages_area.scrollToBottom()
    
    def send_message(self):
        if not self.current_chat_user:
            QMessageBox.warning(self, "Error", "Please select a conversation first")
            return
        
        message = self.message_input.toPlainText().strip()
        if not message:
            QMessageBox.warning(self, "Error", "Please enter a message")
            return
        
        if self.db.send_message(self.user_id, self.current_chat_user, message):
            self.message_input.clear()
            self.load_messages(self.current_chat_user)
            self.load_conversations()
        else:
            QMessageBox.warning(self, "Error", "Failed to send message")
    
    def new_message_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("New Message")
        dialog.setFixedSize(400, 350)
        dialog.setStyleSheet(f"background-color: {COLORS['background']};")
        
        layout = QVBoxLayout(dialog)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        title = QLabel("New Message")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet(f"color: {COLORS['primary']};")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        users = self.db.get_all_users_for_messaging(self.user_id)
        
        if not users:
            layout.addWidget(QLabel("No other users found"))
        else:
            layout.addWidget(QLabel("Select Recipient:"))
            user_combo = QComboBox()
            for user in users:
                user_combo.addItem(f"{user['name']} ({user['email']})", user['user_id'])
            user_combo.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
            layout.addWidget(user_combo)
            
            layout.addWidget(QLabel("Message:"))
            msg_text = QTextEdit()
            msg_text.setPlaceholderText("Type your message here...")
            msg_text.setMaximumHeight(120)
            msg_text.setStyleSheet("padding: 8px; border-radius: 8px; border: 1px solid #14213D;")
            layout.addWidget(msg_text)
            
            btn_layout = QHBoxLayout()
            
            send_btn = QPushButton("Send")
            send_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {COLORS['accent']};
                    color: {COLORS['primary']};
                    padding: 8px 20px;
                    border-radius: 8px;
                }}
            """)
            send_btn.clicked.connect(lambda: self.send_new_message(user_combo.currentData(), msg_text.toPlainText(), dialog))
            btn_layout.addWidget(send_btn)
            
            cancel_btn = QPushButton("Cancel")
            cancel_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {COLORS['error']};
                    color: white;
                    padding: 8px 20px;
                    border-radius: 8px;
                }}
            """)
            cancel_btn.clicked.connect(dialog.reject)
            btn_layout.addWidget(cancel_btn)
            
            layout.addLayout(btn_layout)
        
        dialog.exec_()
    
    def send_new_message(self, receiver_id, message, dialog):
        if not message:
            QMessageBox.warning(self, "Error", "Please enter a message")
            return
        
        if self.db.send_message(self.user_id, receiver_id, message):
            dialog.accept()
            self.load_conversations()
            self.current_chat_user = receiver_id
            user = self.db.get_user_by_id(receiver_id)
            if user:
                self.chat_with_label.setText(f"Chat with {user['name']}")
            self.load_messages(receiver_id)
            QMessageBox.information(self, "Success", "Message sent successfully!")
        else:
            QMessageBox.warning(self, "Error", "Failed to send message")