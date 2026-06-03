class GraphSolution:

    def __init__(self, n):
        self.n = n
        # Список смежности для хранения дерева
        self.graph = [[] for _ in range(n + 1)]
        # Количество писем в каждой вершине
        self.letters = [0] * (n + 1)

    def add_edge(self, v, u):
        self.graph[v].append(u)

    def dfs(self, v, parent):
        # Есть ли письмо в текущей вершине
        need = self.letters[v] > 0
        # Количество необходимых рёбер в поддереве
        edges = 0
        # Максимальная глубина до вершины с письмом
        max_depth = 0 if need else -1

        for to in self.graph[v]:
            if to == parent:
                continue

            child_need, child_edges, child_depth = self.dfs(to, v)

            # Учитываю только те поддеревья, которые содержат письма
            if child_need:
                need = True
                edges += child_edges + 1
                max_depth = max(max_depth, child_depth + 1)

        return need, edges, max_depth

    def solve(self):
        # Запуск DFS из корня дерева
        _, edges, max_depth = self.dfs(1, 0)

        targets = 0
        for i in range(1, self.n + 1):
            if self.letters[i] > 0:
                targets += 1

        # Вычисление минимального количества извинений
        return (2 * edges - max_depth) - (targets - 1)


def load_data(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:

            first_line = file.readline()

            if not first_line:
                print("Файл пуст!")
                return None

            n = int(first_line)

            if n <= 0 or n >= 1000:
                print("Ошибка: неверное количество гнезд!")
                return None

            solver = GraphSolution(n)

            for i in range(1, n + 1):

                line = file.readline()

                if not line:
                    print("Ошибка: не хватает строк!")
                    return None

                data = list(map(int, line.split()))

                cnt = data[0]
                solver.letters[i] = data[1]

                if len(data) != cnt + 2:
                    print("Ошибка в формате строки!")
                    return None

                for v in data[2:]:
                    solver.add_edge(i, v)

            return solver

    except:

        print("Ошибка чтения файла!")
        return None


def save_answer(ans):
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(str(ans))
    print("Ответ сохранён в файл output.txt")


def main():

    solver = None

    # Циклическое меню
    while True:
        print("\nМЕНЮ:")
        print("1. Загрузить данные из файла")
        print("2. Показать дерево")
        print("3. Вычислить ответ")
        print("4. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            filename = input("Введите имя файла: ")
            solver = load_data(filename)

            if solver:
                print("Данные успешно загружены")

        elif choice == "2":
            if not solver:
                print("Сначала загрузите файл!")
            else:
                for i in range(1, solver.n + 1):
                    print(i, solver.letters[i], solver.graph[i])

        elif choice == "3":
            if not solver:
                print("Сначала загрузите файл!")
            else:
                ans = solver.solve()
                print("Минимальное количество извинений: ", ans)
                save_answer(ans)

        elif choice == "4":
            break

        else:
            print("Неверный пункт!")


if __name__ == "__main__":
    main()










