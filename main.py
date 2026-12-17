from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class Root(BoxLayout):
    def __init__(self, **kw):
        super().__init__(orientation="vertical", padding=10, spacing=8, **kw)
        self.cells = []
        self.baris = self.kolom = 0

        self.add_widget(Label(text="ANALISIS NILAI MATRIKS / ARRAY",
                              bold=True, size_hint_y=None, height=40))

        top = BoxLayout(size_hint_y=None, height=48, spacing=8)
        self.in_baris = TextInput(hint_text="Baris (1-5)", input_filter="int",
                                  multiline=False)
        self.in_kolom = TextInput(hint_text="Kolom (1-5)", input_filter="int",
                                  multiline=False)
        btn = Button(text="Buat Grid")
        btn.bind(on_release=self.buat_grid)
        for w in (self.in_baris, self.in_kolom, btn):
            top.add_widget(w)
        self.add_widget(top)

        self.scroll = ScrollView()
        self.grid = GridLayout(cols=1, spacing=6, size_hint_y=None)
        self.grid.bind(minimum_height=self.grid.setter("height"))
        self.scroll.add_widget(self.grid)
        self.add_widget(self.scroll)

        self.btn_hitung = Button(text="Hitung", size_hint_y=None, height=52,
                                 disabled=True)
        self.btn_hitung.bind(on_release=self.hitung)
        self.add_widget(self.btn_hitung)

        self.hasil = Label(text="", size_hint_y=None, height=90, halign="center")
        self.hasil.bind(size=lambda w, s: setattr(w, "text_size", s))
        self.add_widget(self.hasil)

    def buat_grid(self, *_):
        try:
            b, k = int(self.in_baris.text), int(self.in_kolom.text)
        except ValueError:
            self.hasil.text = "Isi baris dan kolom dengan angka."
            return
        if not (1 <= b <= 5 and 1 <= k <= 5):
            self.hasil.text = "Baris dan kolom harus 1-5."
            return
        self.baris, self.kolom = b, k
        self.grid.clear_widgets()
        self.grid.cols = k
        self.cells = []
        for i in range(b):
            row = []
            for j in range(k):
                t = TextInput(hint_text=f"[{i}][{j}]", multiline=False,
                              size_hint_y=None, height=48)
                self.grid.add_widget(t)
                row.append(t)
            self.cells.append(row)
        self.btn_hitung.disabled = False
        self.hasil.text = ""

    def hitung(self, *_):
        data = []
        try:
            for i in range(self.baris):
                data.append([float(self.cells[i][j].text.replace(",", "."))
                             for j in range(self.kolom)])
        except ValueError:
            self.hasil.text = "Input tidak valid, semua kotak harus berisi angka."
            return
        semua = [x for r in data for x in r]
        total = sum(semua)
        rata = total / len(semua)
        maks = max(semua)
        self.hasil.text = (f"Total = {total:g}\nRata-rata = {rata:.2f}\n"
                           f"Nilai Maksimum = {maks:g}")


class MatriksApp(App):
    title = "Analisis Matriks"

    def build(self):
        return Root()


if __name__ == "__main__":
    MatriksApp().run()
