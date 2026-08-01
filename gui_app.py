import sys
import base64
import requests
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QLabel, QTextEdit
)
from PyQt5.QtCore import Qt


class ImageDropLabel(QLabel):
    """Custom QLabel that accepts drag-and-drop of image files."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        self.parent_window = parent  # Reference to main window

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            for url in event.mimeData().urls():
                if url.toLocalFile().lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
                    event.acceptProposedAction()
                    return
        event.ignore()

    def dragMoveEvent(self, event):
        event.acceptProposedAction()

    def dropEvent(self, event):
        if event.mimeData().hasUrls():
            for url in event.mimeData().urls():
                file_path = url.toLocalFile()
                if file_path.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
                    self.parent_window.handle_image_drop(file_path)
                    return


class ImagePromptGenerator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Image Prompt Generator (AI Art) - Qwen2.5-VL 7B")
        self.setGeometry(100, 100, 800, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # --- Image Drop Zone ---
        self.image_label = ImageDropLabel(self)
        self.image_label.setText("Drag and drop an image here")
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("""
            QLabel {
                border: 2px dashed #ccc;
                background-color: #f9f9f9;
                padding: 10px;
                min-height: 200px;
            }
        """)
        main_layout.addWidget(self.image_label)

        # --- Process Button ---
        self.process_button = QPushButton("Generate Prompt")
        self.process_button.clicked.connect(self.generate_prompt)
        main_layout.addWidget(self.process_button)

        # --- Output Text Area ---
        main_layout.addWidget(QLabel("Generated Detailed Prompt:"))
        self.prompt_text = QTextEdit()
        self.prompt_text.setPlaceholderText("The detailed prompt will appear here...")
        main_layout.addWidget(self.prompt_text)

        self.current_image_path = None

    def handle_image_drop(self, path):
        self.current_image_path = path
        self.image_label.setText(f"Image loaded:\n{path}")
        print(f"DEBUG: Image path received: {path}")

    def generate_prompt(self):
        if not self.current_image_path:
            self.prompt_text.setText("Error: Please drag and drop an image first.")
            return

        try:
            # 1. Convert image to base64 e limpa quebras de linha
            with open(self.current_image_path, "rb") as f:
                img_data = base64.b64encode(f.read()).decode("utf-8").replace("\n", "")

            # 2. Configura o payload para o qwen2.5vl:7b
            payload = {
                "model": "qwen2.5vl:7b",  # Tag exata para a versão de 7B
                "messages": [
                    {
                        "role": "user",
                        "content": "Describe this image in extreme detail for an AI art generator. Break down the subject, environment, lighting, style, and specific technical modifiers.",
                        "images": [img_data]
                    }
                ],
                "stream": False
            }

            self.prompt_text.setText("qwen2.5vl:7b is analyzing your image... Please wait...")
            QApplication.processEvents()  # Atualiza a interface gráfica antes do request

            response = requests.post(
                "http://localhost:11434/api/chat",
                json=payload
            )

            if response.status_code == 200:
                result = response.json()["message"]["content"]
                self.prompt_text.setText(result)
            else:
                self.prompt_text.setText(f"Ollama Error Status: {response.status_code}\n{response.text}")

        except Exception as e:
            self.prompt_text.setText(f"Error communicating with Ollama:\n{e}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ImagePromptGenerator()
    window.show()
    sys.exit(app.exec_())