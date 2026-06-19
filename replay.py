class ReplayEngine:
    def __init__(self, df):
        self.df = df
        self.current_index = 100

    def next(self):
        if self.current_index < len(self.df) - 1:
            self.current_index += 1

    def previous(self):
        if self.current_index > 1:
            self.current_index -= 1

    def get_visible_data(self):
        return self.df.iloc[: self.current_index + 1]
