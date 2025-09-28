class ExpertSystem:
    def __init__(self, budget):
        self.budget = budget
        self.rules = self.load_rules()

    def load_rules(self):
        # Base de conocimiento (K.B.) en forma de reglas
        rules = {
            'rule1': lambda b: 'bajo' if b <= 5000 else None,
            'rule2': lambda b: 'medio' if 5000 < b <= 10000 else None,
            'rule3': lambda b: 'alto' if b > 10000 else None
        }
        return rules

    def inference_engine(self):
        # Motor de inferencia
        for rule_name, rule_func in self.rules.items():
            result = rule_func(self.budget)
            if result:
                return result
        return None