"""
題庫管理系統
"""

import random
from typing import Dict, List, Optional


class Question:
    """單道題目"""
    
    def __init__(self, question_id: int, content: str, options: List[str], 
                 correct_answer: str, category: str = ""):
        self.id = question_id
        self.content = content
        self.options = options
        self.correct_answer = correct_answer
        self.category = category
    
    def get_info(self) -> Dict:
        """獲取題目信息"""
        return {
            'id': self.id,
            'content': self.content,
            'options': self.options,
            'correct_answer': self.correct_answer,
            'category': self.category
        }


class QuestionBank:
    """題庫管理"""
    
    def __init__(self):
        self.questions = {}  # {id: Question}
        self.used_questions = set()  # 本輪已使用題目的ID
        self._initialize_question_bank()
    
    def _initialize_question_bank(self):
        """初始化題庫 - 12道示例題目"""
        sample_questions = [
            {
                'id': 1,
                'content': '台灣的首都是？',
                'options': ['A. 台北市', 'B. 台中市', 'C. 高雄市', 'D. 新竹市'],
                'correct_answer': 'A',
                'category': '地理'
            },
            {
                'id': 2,
                'content': '日本的首都是？',
                'options': ['A. 京都', 'B. 大阪', 'C. 東京', 'D. 橫濱'],
                'correct_answer': 'C',
                'category': '地理'
            },
            {
                'id': 3,
                'content': '埃及的首都是？',
                'options': ['A. 亞歷山大', 'B. 開羅', 'C. 吉薩', 'D. 盧克索'],
                'correct_answer': 'B',
                'category': '地理'
            },
            {
                'id': 4,
                'content': '法國的首都是？',
                'options': ['A. 馬賽', 'B. 里昂', 'C. 巴黎', 'D. 尼斯'],
                'correct_answer': 'C',
                'category': '地理'
            },
            {
                'id': 5,
                'content': '誰是第一位美國總統？',
                'options': ['A. 湯瑪斯·傑佛遜', 'B. 喬治·華盛頓', 'C. 亞伯拉罕·林肯', 'D. 羅斯福'],
                'correct_answer': 'B',
                'category': '歷史'
            },
            {
                'id': 6,
                'content': '萬里長城是哪個國家建造的？',
                'options': ['A. 日本', 'B. 韓國', 'C. 中國', 'D. 越南'],
                'correct_answer': 'C',
                'category': '歷史'
            },
            {
                'id': 7,
                'content': '地球上最大的洋是？',
                'options': ['A. 大西洋', 'B. 印度洋', 'C. 北冰洋', 'D. 太平洋'],
                'correct_answer': 'D',
                'category': '地理'
            },
            {
                'id': 8,
                'content': '人體最大的器官是？',
                'options': ['A. 心臟', 'B. 肺', 'C. 皮膚', 'D. 肝臟'],
                'correct_answer': 'C',
                'category': '科學'
            },
            {
                'id': 9,
                'content': '光速是多少？',
                'options': ['A. 30萬公里/秒', 'B. 3萬公里/秒', 'C. 300萬公里/秒', 'D. 3000萬公里/秒'],
                'correct_answer': 'A',
                'category': '科學'
            },
            {
                'id': 10,
                'content': '"莎士比亞"是哪個國家的文學家？',
                'options': ['A. 法國', 'B. 德國', 'C. 英國', 'D. 義大利'],
                'correct_answer': 'C',
                'category': '文學'
            },
            {
                'id': 11,
                'content': '"三國演義"是誰寫的？',
                'options': ['A. 施耐庵', 'B. 羅貫中', 'C. 吳承恩', 'D. 曹雪芹'],
                'correct_answer': 'B',
                'category': '文學'
            },
            {
                'id': 12,
                'content': '金字塔主要位於哪個國家？',
                'options': ['A. 利比亞', 'B. 蘇丹', 'C. 埃及', 'D. 摩洛哥'],
                'correct_answer': 'C',
                'category': '歷史'
            }
        ]
        
        for q in sample_questions:
            question = Question(
                question_id=q['id'],
                content=q['content'],
                options=q['options'],
                correct_answer=q['correct_answer'],
                category=q['category']
            )
            self.questions[q['id']] = question
    
    def add_question(self, question_id: int, content: str, options: List[str],
                    correct_answer: str, category: str = ""):
        """添加新題目"""
        question = Question(question_id, content, options, correct_answer, category)
        self.questions[question_id] = question
    
    def get_question(self, question_id: int) -> Optional[Question]:
        """獲取指定題目"""
        return self.questions.get(question_id)
    
    def get_random_unused_question(self) -> Optional[Question]:
        """獲取一道未使用過的題目"""
        available_ids = [qid for qid in self.questions.keys() if qid not in self.used_questions]
        
        if not available_ids:
            return None
        
        question_id = random.choice(available_ids)
        self.used_questions.add(question_id)
        return self.questions[question_id]
    
    def mark_question_used(self, question_id: int):
        """標記題目已使用"""
        self.used_questions.add(question_id)
    
    def reset_used_questions(self):
        """重置已使用題目 (題庫循環)"""
        self.used_questions.clear()
    
    def get_total_questions_count(self) -> int:
        """獲取總題目數"""
        return len(self.questions)
    
    def get_used_questions_count(self) -> int:
        """獲取本輪已使用題目數"""
        return len(self.used_questions)
    
    def get_available_questions_count(self) -> int:
        """獲取本輪可用題目數"""
        return len(self.questions) - len(self.used_questions)
    
    def get_bank_status(self) -> Dict:
        """獲取題庫狀態"""
        return {
            'total': self.get_total_questions_count(),
            'used': self.get_used_questions_count(),
            'available': self.get_available_questions_count()
        }
    
    def get_all_questions(self) -> List[Question]:
        """獲取所有題目"""
        return list(self.questions.values())

