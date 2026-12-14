"""Feasibility analysis; no password data or guessing software."""
from fractions import Fraction
import json,sys
from pathlib import Path

def compatible(n,printed):
 return [k for k in range(n+1) if Fraction(2*printed-1,2)<=Fraction(100*k,n)<Fraction(2*printed+1,2)]
def bounds(n,success,endpoint,budget):
 if budget<endpoint:return (0,success)
 if budget==endpoint:return (success,success)
 return (success,n)
def analyze():
 control=compatible(146,11);mnemonic=compatible(144,4)
 comparisons=[]
 for budget in (400000,1200000):
  options=[]
  for c in control:
   for m in mnemonic:
    cl,ch=bounds(146,c,1200000,budget);ml,mh=bounds(144,m,400000,budget)
    options.append((Fraction(ml,144)-Fraction(ch,146),Fraction(mh,144)-Fraction(cl,146)))
  lo=min(a for a,b in options);hi=max(b for a,b in options)
  comparisons.append({'hypothetical_common_distinct_guess_budget':budget,'lower_difference':float(lo),'upper_difference':float(hi),'lower_fraction':str(lo),'upper_fraction':str(hi),'zero_in_interval':lo<=0<=hi})
 return {'source':'Kuo, Romanosky, Cranor, SOUPS2006','rounding_assumption':'nearest whole percent; lower inclusive, upper exclusive','control':{'n':146,'printed_percent':11,'compatible_success_counts':control,'nominal_dictionary_entries':1200000},'mnemonic':{'n':144,'printed_percent':4,'compatible_success_counts':mnemonic,'nominal_dictionary_entries':400000},'comparisons':comparisons,'actual_equal_guess_measurement':False,'limitations':['Published dictionary entries do not establish distinct guesses after permutations.','Intervals require a hypothetical nested guess ordering and endpoint interpretation.','Different survey groups; no causal treatment effect or population conclusion.','65% phrase search availability is not observed attack success.']}
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True);(out/'results.json').write_text(json.dumps(analyze(),indent=2)+'\n')
