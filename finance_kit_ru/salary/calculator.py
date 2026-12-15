from dataclasses import dataclass

@dataclass
class SalaryCalculator:
    """Калькулятор зарплаты с учётом всех налогов и взносов"""
    
    gross: float
    
    NDFL_RATE = 0.13
    PFR_RATE = 0.22
    FOMS_RATE = 0.051
    FSS_RATE = 0.029
    
    def calculate(self) -> dict:
        ndfl = self.gross * self.NDFL_RATE
        net_to_employee = self.gross - ndfl
        
        pfr = self.gross * self.PFR_RATE
        foms = self.gross * self.FOMS_RATE
        fss = self.gross * self.FSS_RATE
        
        total_insurance = pfr + foms + fss
        total_employer_cost = self.gross + total_insurance
        
        return {
            "gross": self.gross,
            "ndfl": round(ndfl, 2),
            "net_to_employee": round(net_to_employee, 2),
            "insurance_breakdown": {
                "pfr": round(pfr, 2),
                "foms": round(foms, 2),
                "fss": round(fss, 2),
            },
            "total_insurance": round(total_insurance, 2),
            "total_employer_cost": round(total_employer_cost, 2),
        }
