"""
Güvenlik Modülü
SQL Injection koruması, input validasyon ve sanitization
"""

import re
import hashlib
from typing import Tuple, List, Optional, Any
from datetime import datetime


class SQLSecurityValidator:
    """SQL sorgu güvenlik doğrulayıcı"""
    
    # Tehlikeli SQL anahtar kelimeleri
    # NOT: -- ve /* */ yorumları SQL'de meşru kullanımdır, engellenmemeli!
    DANGEROUS_KEYWORDS = [
        'DROP DATABASE',
        'DROP SCHEMA',
        'TRUNCATE DATABASE',
        'FORMAT',
        'SHUTDOWN',
        'EXEC ',
        'EXECUTE ',
        'xp_cmdshell',
        'sp_executesql',
        'WAITFOR DELAY',
        'BENCHMARK(',
        'SLEEP(',
    ]
    
    # SQL Injection pattern'leri (bunlar tehlikeli)
    INJECTION_PATTERNS = [
        "'; --",      # String sonlandırıp yorum
        "' OR '1'='1",  # Classic injection
        "' OR 1=1",
        "1=1; --",
        "'; DROP",    # Injection + DROP
        "'; DELETE",
        "'; UPDATE",
        "UNION SELECT NULL",
    ]
    
    # İzin verilen SQL komutları (whitelist)
    ALLOWED_COMMANDS = [
        'SELECT', 'INSERT', 'UPDATE', 'DELETE',
        'CREATE TABLE', 'CREATE INDEX', 'CREATE VIEW',
        'ALTER TABLE', 'DROP TABLE', 'DROP INDEX', 'DROP VIEW',
        'PRAGMA', 'EXPLAIN', 'VACUUM', 'ANALYZE',
        'BEGIN', 'COMMIT', 'ROLLBACK',
        'ATTACH', 'DETACH',
    ]
    
    # Tablo/sütun adları için geçerli karakter deseni
    IDENTIFIER_PATTERN = re.compile(r'^[a-zA-Z_][a-zA-Z0-9_]*$')
    
    @classmethod
    def validate_query(cls, query: str) -> Tuple[bool, str, str]:
        """
        SQL sorgusunu güvenlik açısından doğrula
        
        Returns:
            Tuple[bool, str, str]: (geçerli_mi, risk_seviyesi, mesaj)
            risk_seviyesi: 'safe', 'warning', 'danger'
        """
        if not query or not query.strip():
            return False, 'danger', "Sorgu boş olamaz!"
        
        query_upper = query.upper().strip()
        
        # Yorumları temizle (-- ve /* */ meşru SQL yorumlarıdır)
        query_without_comments = cls._remove_sql_comments(query)
        query_clean_upper = query_without_comments.upper()
        
        # Tehlikeli anahtar kelime kontrolü
        for keyword in cls.DANGEROUS_KEYWORDS:
            if keyword.upper() in query_clean_upper:
                return False, 'danger', f"🚫 Güvenlik: '{keyword}' kullanımı engellendi!"
        
        # SQL Injection pattern kontrolü
        for pattern in cls.INJECTION_PATTERNS:
            if pattern.upper() in query_upper:
                return False, 'danger', f"🚫 Güvenlik: Şüpheli pattern tespit edildi!"
        
        # Birden fazla statement kontrolü
        # Yorumları çıkardıktan sonra kontrol et
        statements = [s.strip() for s in query_without_comments.split(';') if s.strip()]
        if len(statements) > 1:
            # Her statement'ı kontrol et
            for stmt in statements:
                stmt_upper = stmt.upper().strip()
                if stmt_upper and not any(stmt_upper.startswith(cmd) for cmd in cls.ALLOWED_COMMANDS):
                    return False, 'danger', "🚫 Çoklu sorgu tespit edildi! Bu güvenlik riski oluşturabilir."
            return True, 'warning', "⚠️ Çoklu sorgu tespit edildi. Dikkatli olun."
        
        # İzin verilen komut kontrolü (yorumsuz sorgu üzerinde)
        # Boş satırları ve yorumları atla
        first_command = query_clean_upper.strip()
        is_allowed = any(first_command.startswith(cmd) for cmd in cls.ALLOWED_COMMANDS)
        if not is_allowed and first_command:
            return False, 'danger', f"🚫 Bu sorgu türü desteklenmiyor!"
        
        # Union injection kontrolü
        if 'UNION' in query_clean_upper and 'SELECT' in query_clean_upper:
            union_count = query_clean_upper.count('UNION')
            if union_count > 2:
                return True, 'warning', "⚠️ Çoklu UNION tespit edildi. Sorguyu kontrol edin."
        
        return True, 'safe', "✅ Sorgu güvenli görünüyor."
    
    @classmethod
    def _remove_sql_comments(cls, query: str) -> str:
        """
        SQL yorumlarını temizle (validasyon için)
        -- tek satır yorumları ve /* */ blok yorumları
        """
        import re
        
        # Blok yorumları kaldır /* ... */
        query = re.sub(r'/\*.*?\*/', '', query, flags=re.DOTALL)
        
        # Tek satır yorumları kaldır -- ...
        query = re.sub(r'--.*$', '', query, flags=re.MULTILINE)
        
        return query
    
    @classmethod
    def validate_identifier(cls, name: str) -> Tuple[bool, str]:
        """
        Tablo veya sütun adını doğrula
        
        Args:
            name: Tablo veya sütun adı
            
        Returns:
            Tuple[bool, str]: (geçerli_mi, mesaj)
        """
        if not name:
            return False, "İsim boş olamaz!"
        
        # Uzunluk kontrolü
        if len(name) > 128:
            return False, "İsim çok uzun (max 128 karakter)!"
        
        # Geçerli karakter kontrolü
        if not cls.IDENTIFIER_PATTERN.match(name):
            return False, f"'{name}' geçersiz karakterler içeriyor! Sadece harf, rakam ve _ kullanın."
        
        # SQL anahtar kelime kontrolü
        sql_keywords = ['SELECT', 'FROM', 'WHERE', 'TABLE', 'INDEX', 'DROP', 'DELETE', 'INSERT', 'UPDATE']
        if name.upper() in sql_keywords:
            return False, f"'{name}' SQL anahtar kelimesi olarak kullanılamaz!"
        
        return True, "Geçerli isim"
    
    @classmethod
    def sanitize_value(cls, value: Any) -> Any:
        """
        Değeri güvenli hale getir (string escape)
        
        NOT: Bu fonksiyon parameterized query'lerin yerini ALMAZ!
        Sadece ekstra güvenlik katmanı olarak kullanılmalıdır.
        """
        if value is None:
            return None
        
        if isinstance(value, str):
            # SQL injection karakterlerini escape et
            sanitized = value.replace("'", "''")
            sanitized = sanitized.replace("\\", "\\\\")
            # Null byte injection önleme
            sanitized = sanitized.replace("\x00", "")
            return sanitized
        
        return value
    
    @classmethod
    def escape_identifier(cls, name: str) -> str:
        """
        Tablo/sütun adını güvenli şekilde escape et
        SQLite için backtick kullanır
        """
        # Önce validate et
        is_valid, msg = cls.validate_identifier(name)
        if not is_valid:
            raise ValueError(msg)
        
        # Backtick ile sarmalama
        return f"`{name}`"
    
    @classmethod
    def build_safe_query(cls, template: str, table: str = None, 
                        columns: List[str] = None, 
                        where_column: str = None) -> str:
        """
        Güvenli sorgu oluştur (identifier'lar için)
        
        Örnek:
            build_safe_query(
                "SELECT {columns} FROM {table} WHERE {where} = ?",
                table="users",
                columns=["id", "name"],
                where_column="id"
            )
        """
        result = template
        
        if table:
            result = result.replace("{table}", cls.escape_identifier(table))
        
        if columns:
            escaped_cols = [cls.escape_identifier(col) for col in columns]
            result = result.replace("{columns}", ", ".join(escaped_cols))
        
        if where_column:
            result = result.replace("{where}", cls.escape_identifier(where_column))
        
        return result


class InputValidator:
    """Kullanıcı girdi doğrulayıcı"""
    
    @staticmethod
    def validate_file_path(path: str) -> Tuple[bool, str]:
        """Dosya yolu doğrula"""
        if not path:
            return False, "Dosya yolu boş olamaz!"
        
        # Path traversal saldırısı kontrolü
        dangerous_patterns = ['../', '..\\', '%2e%2e', '%252e']
        for pattern in dangerous_patterns:
            if pattern in path.lower():
                return False, "🚫 Geçersiz dosya yolu!"
        
        return True, "Geçerli yol"
    
    @staticmethod
    def validate_database_alias(alias: str) -> Tuple[bool, str]:
        """Veritabanı takma adını doğrula"""
        if not alias:
            return False, "Takma ad boş olamaz!"
        
        if len(alias) > 50:
            return False, "Takma ad çok uzun (max 50 karakter)!"
        
        # Sadece alfanumerik ve alt çizgi
        if not re.match(r'^[a-zA-Z][a-zA-Z0-9_]*$', alias):
            return False, "Takma ad sadece harf, rakam ve _ içerebilir!"
        
        return True, "Geçerli takma ad"


class AuditLogger:
    """Güvenlik denetim günlükçüsü"""
    
    def __init__(self, log_file: str = "logs/security_audit.log"):
        self.log_file = log_file
        self._ensure_log_dir()
    
    def _ensure_log_dir(self):
        """Log dizininin var olduğundan emin ol"""
        import os
        log_dir = os.path.dirname(self.log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)
    
    def log_query(self, query: str, user: str = "system", 
                  db_alias: str = None, risk_level: str = "safe"):
        """Sorgu çalıştırma olayını logla"""
        timestamp = datetime.now().isoformat()
        query_hash = hashlib.md5(query.encode()).hexdigest()[:8]
        
        log_entry = (
            f"[{timestamp}] "
            f"USER={user} | "
            f"DB={db_alias or 'N/A'} | "
            f"RISK={risk_level} | "
            f"HASH={query_hash} | "
            f"QUERY={query[:200]}{'...' if len(query) > 200 else ''}\n"
        )
        
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
        except Exception:
            pass  # Log hatası uygulamayı durdurmamalı
    
    def log_security_event(self, event_type: str, details: str, 
                          severity: str = "INFO"):
        """Güvenlik olayını logla"""
        timestamp = datetime.now().isoformat()
        
        log_entry = (
            f"[{timestamp}] "
            f"SECURITY | "
            f"SEVERITY={severity} | "
            f"TYPE={event_type} | "
            f"DETAILS={details}\n"
        )
        
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
        except Exception:
            pass


# Global audit logger instance
audit_logger = AuditLogger()

