class Workflow:
    def __init__(self):
        self.states = []
        self.transitions = {}

    def add_state(self, state):
        self.states.append(state)

    def add_transition(self, from_state, to_state, condition):
        if from_state not in self.transitions:
            self.transitions[from_state] = []
        self.transitions[from_state].append((to_state, condition))

    def get_next_state(self, current_state, context):
        if current_state in self.transitions:
            for transition in self.transitions[current_state]:
                if transition[1](context):
                    return transition[0]
        return current_state

    def run(self, initial_state, context):
        current_state = initial_state
        while True:
            next_state = self.get_next_state(current_state, context)
            if next_state == current_state:
                break
            current_state = next_state

    def add_action(self, state, action):
        if state not in self.actions:
            self.actions[state] = []
        self.actions[state].append(action)

    def run_actions(self, state, context):
        if state in self.actions:
            for action in self.actions[state]:
                action(context)


class Context:
    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value):
        self.data[key] = value


def is_approved(context):
    return context.get('approved') == True


def approve(context):
    context.set('approved', True)


def reject(context):
    context.set('approved', False)


workflow = Workflow()
workflow.add_state('new')
workflow.add_state('approved')
workflow.add_state('rejected')
workflow.add_transition('new', 'approved', is_approved)
workflow.add_transition('new', 'rejected', lambda context: not is_approved(context))
workflow.actions = {}
workflow.add_action('approved', approve)
workflow.add_action('rejected', reject)

context = Context()
context.set('approved', False)
workflow.run('new', context)
print(context.get('approved'))