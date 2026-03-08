class RoadmapDrafting:
    def __init__(self):
        self.features = [  # This should be populated by the identified top 5 features
            'Feature 1',
            'Feature 2',
            'Feature 3',
            'Feature 4',
            'Feature 5'
        ]
    def draft(self):
        print('Drafting product roadmap with the following features: ' + ', '.join(self.features))
