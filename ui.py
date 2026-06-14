from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QTableWidget,
    QTableWidgetItem
)

from database import add_game, get_games


class GameVaultUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("GameVault")
        self.resize(900, 500)

        self.setup_ui()
        self.load_games()

    def setup_ui(self):
        main_layout = QVBoxLayout()

        self.title_input = QLineEdit()
        self.genre_input = QLineEdit()
        self.year_input = QLineEdit()
        self.rating_input = QLineEdit()

        self.status_combo = QComboBox()
        self.status_combo.addItems([
            "Не начата",
            "В процессе",
            "Пройдена"
        ])

        self.platform_combo = QComboBox()
        self.platform_combo.addItems([
            "PC",
            "PS5",
            "Xbox",
            "Switch"
        ])

        main_layout.addWidget(QLabel("Название"))
        main_layout.addWidget(self.title_input)

        main_layout.addWidget(QLabel("Жанр"))
        main_layout.addWidget(self.genre_input)

        main_layout.addWidget(QLabel("Год"))
        main_layout.addWidget(self.year_input)

        main_layout.addWidget(QLabel("Рейтинг"))
        main_layout.addWidget(self.rating_input)

        main_layout.addWidget(QLabel("Статус"))
        main_layout.addWidget(self.status_combo)

        main_layout.addWidget(QLabel("Платформа"))
        main_layout.addWidget(self.platform_combo)

        buttons_layout = QHBoxLayout()

        self.add_button = QPushButton("Добавить")
        self.clear_button = QPushButton("Очистить")

        buttons_layout.addWidget(self.add_button)
        buttons_layout.addWidget(self.clear_button)

        main_layout.addLayout(buttons_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Название",
            "Жанр",
            "Год",
            "Рейтинг",
            "Статус",
            "Платформа"
        ])

        main_layout.addWidget(self.table)

        self.setLayout(main_layout)

        self.add_button.clicked.connect(self.save_game)
        self.clear_button.clicked.connect(self.clear_fields)

    def save_game(self):
        title = self.title_input.text()
        genre = self.genre_input.text()
        year = self.year_input.text()
        rating = self.rating_input.text()
        status = self.status_combo.currentText()
        platform = self.platform_combo.currentText()

        add_game(
            title,
            genre,
            year,
            rating,
            status,
            platform
        )

        self.load_games()
        self.clear_fields()

    def load_games(self):
        games = get_games()

        self.table.setRowCount(len(games))

        for row, game in enumerate(games):
            for col, value in enumerate(game):
                self.table.setItem(
                    row,
                    col,
                    QTableWidgetItem(str(value))
                )

    def clear_fields(self):
        self.title_input.clear()
        self.genre_input.clear()
        self.year_input.clear()
        self.rating_input.clear()

        self.status_combo.setCurrentIndex(0)
        self.platform_combo.setCurrentIndex(0)