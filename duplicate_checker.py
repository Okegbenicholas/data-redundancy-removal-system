import hashlib
import os

class Validator:
    @staticmethod
    def get_file_hash(filepath):
        """Generate SHA-256 hash of a file for duplicate detection"""
        try:
            hash_sha = hashlib.sha256()
            with open(filepath, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_sha.update(chunk)
            return hash_sha.hexdigest()
        except Exception as e:
            print(f"Error hashing {filepath}: {e}")
            return None

    @staticmethod
    def is_valid_file(filepath, min_size_kb=10):
        """Check if file is valid for scanning"""
        if not os.path.exists(filepath) or os.path.isdir(filepath):
            return False
        return os.path.getsize(filepath) >= min_size_kb * 1024

    @staticmethod
    def get_file_info(filepath):
        try:
            stats = os.stat(filepath)
            return {
                'filename': os.path.basename(filepath),
                'filepath': filepath,
                'size': stats.st_size,
                'modified': stats.st_mtime
            }
        except Exception:
            return None