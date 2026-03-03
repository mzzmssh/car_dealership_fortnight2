class Vehicle:
    # User-facing properties:
    #   id: int
    #   model: string
    #   year_first_produced: int
    #   in_production: boolean
    #   manufacturer_id: int

    def __init__(self, id, model, year_first_produced, in_production, manufacturer_id):
            # Parameters:
            #   id: int
            #   model: string
            #   year_first_produced: int
            #   in_production: boolean
            #   manufacturer_id: int
            # Side-effects:
            #   Sets all the above properties
            self.id = id
            self.model = model
            self.year_first_produced = year_first_produced
            self.in_production = in_production
            self.manufacturer_id = manufacturer_id
    
    def format(self):
            # Returns:
            #   string in the form:
            #   "* Focus, started production 1998 (no longer in production)"
            #   "* Kuga, started production 2008"
            if self.in_production:
                   return f"* {self.model}, started production {self.year_first_produced}"
            else:
                   return (
                          f"* {self.model}, started production {self.year_first_produced} " 
                          "(no longer in production)"
                   )