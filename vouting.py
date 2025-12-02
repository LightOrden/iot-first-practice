class Candidate:
    def __init__(self, name, voutes):
        self.__name = name
        if (voutes):
            self.__voutes = voutes
        else:
            self.__voutes = 0

    def __del__(self):
        print(f"Destructor: object Candidate('{self.__name}') deleted")

    def percent(self, total_voutes):
        tmp = 0
        if total_voutes:
            tmp = (self.__voutes / total_voutes) * 100
        return tmp

    def set_name(self, name):
        self.__name = name

    def set_voutes(self, voutes):
        if (voutes):
            self.__voutes = voutes
        else:
            self.__voutes = 0

    def get_name(self):
        return self.__name

    def get_voutes(self):
        return self.__voutes


class Elections:
    def __init__(self):
        self.__candidates = []

    def add_candidate(self, candidate):
        self.__candidates.append(candidate)

    def total_voutes(self):
        total = 0
        for c in self.__candidates:
            total += c.get_voutes()
        return total

    def winner(self):
        if not self.__candidates:
            return None
        winner = self.__candidates[0]
        for c in self.__candidates:
            if c.get_voutes() > winner.get_voutes():
                winner = c
        return winner

    def show_results(self):
        total = self.total_voutes()
        print("\nElection Results:")
        for c in self.__candidates:
            print(f"{c.get_name()} - {c.get_voutes()} votes ({c.percent(total):.2f}%)")

        win = self.winner()
        if win:
            print(f"\nWinner: {win.get_name()} with {win.get_voutes()} votes")


def main():
    election = Elections()
    print("Enter data for 5 candidates:")
    for i in range(5):
        name = input(f"Enter candidate #{i + 1} name: ")
        voutes = int(input(f"Enter number of votes for {name}: "))
        c = Candidate(name, voutes)
        election.add_candidate(c)

    election.show_results()


if __name__ == "__main__":
    main()
