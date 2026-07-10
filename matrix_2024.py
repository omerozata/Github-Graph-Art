import os
import subprocess
from datetime import datetime, timedelta

# Matrix Çekirdek Şeması: Kusursuz Simetri ve Derin Fosfor Protokolü
FONT = {
    'T': [[1,1,1,1,1],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0],[0,0,1,0,0]],
    'H': [[1,0,0,1],[1,0,0,1],[1,0,0,1],[1,1,1,1],[1,0,0,1],[1,0,0,1],[1,0,0,1]],
    'E': [[1,1,1,1],[1,0,0,0],[1,0,0,0],[1,1,1,0],[1,0,0,0],[1,0,0,0],[1,1,1,1]],
    'M': [[1,0,0,0,1],[1,1,0,1,1],[1,0,1,0,1],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1],[1,0,0,0,1]],
    'A': [[0,1,1,0],[1,0,0,1],[1,0,0,1],[1,1,1,1],[1,0,0,1],[1,0,0,1],[1,0,0,1]],
    'R': [[1,1,1,0],[1,0,0,1],[1,0,0,1],[1,1,1,0],[1,0,1,0],[1,0,0,1],[1,0,0,1]],
    'I': [[1,1,1],[0,1,0],[0,1,0],[0,1,0],[0,1,0],[0,1,0],[1,1,1]],  
    'X': [[1,0,0,0,1],[1,0,0,0,1],[0,1,0,1,0],[0,0,1,0,0],[0,1,0,1,0],[1,0,0,0,1],[1,0,0,0,1]],
    ' ': [[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0],[0,0,0]]
}

class ContributionMatrix:
    def __init__(self, target_year: int = 2024, commits_per_pixel: int = 25):
        self.target_year = target_year
        self.commits_per_pixel = commits_per_pixel
        self.cols = 53
        self.rows = 7
        self.grid = [[0] * self.cols for _ in range(self.rows)]
        self.start_date = self._get_grid_start_date()

    def _get_grid_start_date(self) -> datetime:
        dt = datetime(self.target_year, 1, 1)
        while dt.weekday() != 6:
            dt -= timedelta(days=1)
        return dt

    def build_layout(self, text: str) -> None:
        matrix = [[] for _ in range(self.rows)]
        for char in text.upper():
            char_map = FONT.get(char, FONT[' '])
            for r in range(self.rows):
                matrix[r].extend(char_map[r])
                if char != ' ':
                    matrix[r].append(0)

        width = len(matrix[0])
        if width > self.cols:
            raise ValueError(f"Sistem Hatası: Tasarım taşıma kapasitesini aşıyor ({width} birim).")

        # Merkezleme Algoritması: 51 Sütunluk Izgara Boyunca Yörünge Hizalaması
        offset = (self.cols - width) // 2

        for r in range(self.rows):
            for c in range(width):
                self.grid[r][offset + c] = matrix[r][c]

    def execute_commits(self) -> None:
        if not os.path.exists(".git"):
            subprocess.run(["git", "init"], check=True)
        
        print(f"\n[+] Ağ Geçidi Açılıyor: Zaman Çizelgesi Senkronizasyonu Başladı...")
        print(f"[+] Hedef Yıl: {self.target_year} | Sinyal Yoğunluğu: {self.commits_per_pixel} (Maksimum Overdrive)")
        print("-" * 75)

        total_pixels = sum(sum(row) for row in self.grid)
        processed = 0

        for c in range(self.cols):
            for r in range(self.rows):
                if self.grid[r][c] == 1:
                    commit_date = self.start_date + timedelta(days=(c * 7) + r)
                    self._commit(commit_date)
                    
                    processed += 1
                    print(f"[*] Veri Akışı: {processed:03d}/{total_pixels} Düğüm Aktif | Sektör: {c+1:02d} | Zaman Damgası: {commit_date.strftime('%Y-%m-%d')}")
        
        print("-" * 75)
        print("[+] Döngü Tamamlandı. Zaman çizelgesi manipüle edildi. Ağa bağlanmaya hazır.")

    def _commit(self, date: datetime) -> None:
        timestamp = date.strftime("%Y-%m-%dT12:00:00")
        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = timestamp
        env["GIT_COMMITTER_DATE"] = timestamp

        for _ in range(self.commits_per_pixel):
            subprocess.run(
                ["git", "commit", "--allow-empty", "-m", "chronos_anomaly: matrix node established"],
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )

if __name__ == "__main__":
    engine = ContributionMatrix(target_year=2024, commits_per_pixel=25)
    engine.build_layout("THE MATRIX")
    engine.execute_commits()