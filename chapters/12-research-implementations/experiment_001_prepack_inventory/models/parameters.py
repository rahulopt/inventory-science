from dataclasses import dataclass

@dataclass
class ModelParameters:
    data: dict
    sets: tuple

    def index(self, table, *keys):
        return {tuple(r[k] for k in keys): r for r in self.data[table]}

def make_parameters(data):
    I,P,J,K,T = ([r[k] for r in data[a]] for a,k in [
        ("sku","sku_id"),("pack","pack_id"),("fdc","fdc_id"),
        ("zone","zone_id"),("period","period_id")])
    T = sorted(T)
    S = T + [T[-1]+1]
    return ModelParameters(data, (I,P,J,K,T,S))
