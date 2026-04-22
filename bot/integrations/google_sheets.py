import logging
from typing import Optional

import gspread
from google.oauth2.service_account import Credentials

from bot.config.config import GOOGLE_CREDENTIALS, GOOGLE_SPREADSHEET_ID

logger = logging.getLogger(__name__)


class GoogleSheetsClient:
    """Клиент для работы с Google Sheets"""
    
    def __init__(self):
        self.client: Optional[gspread.Client] = None
        self.spreadsheet: Optional[gspread.Spreadsheet] = None
        self.worksheet: Optional[gspread.Worksheet] = None
        self._initialize()
    
    def _initialize(self) -> None:
        """Инициализация подключения к Google Sheets"""
        if not GOOGLE_CREDENTIALS:
            logger.warning('GOOGLE_CREDENTIALS не настроен')
            return
        
        if not GOOGLE_SPREADSHEET_ID:
            logger.warning('GOOGLE_SPREADSHEET_ID не настроен')
            return
        
        try:
            credentials = Credentials.from_service_account_info(
                eval(GOOGLE_CREDENTIALS),
                scopes=['https://www.googleapis.com/auth/spreadsheets']
            )
            self.client = gspread.authorize(credentials)
            self.spreadsheet = self.client.open_by_key(GOOGLE_SPREADSHEET_ID)
            self.worksheet = self.spreadsheet.sheet1
            logger.info('Подключение к Google Sheets успешно')
        except Exception as e:
            logger.error(f'Ошибка подключения к Google Sheets: {e}')
    
    def add_order(self, order_data: dict) -> bool:
        """
        Добавление заказа в Google Sheets.
        
        order_data: {
            'date': str,
            'name': str,
            'phone': str,
            'address': str,
            'quantity': int,
            'delivery': str
        }
        """
        if not self.worksheet:
            logger.error('Google Sheets не подключён')
            return False
        
        try:
            row = [
                order_data['date'],
                order_data['name'],
                order_data['phone'],
                order_data['address'],
                order_data['quantity'],
                order_data['delivery']
            ]
            self.worksheet.append_row(row)
            logger.info(f'Заказ добавлен в Google Sheets: {order_data["name"]}')
            return True
        except Exception as e:
            logger.error(f'Ошибка записи заказа в Google Sheets: {e}')
            return False


# Глобальный экземпляр клиента
sheets_client = GoogleSheetsClient()
