from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    result={"mean":0 , "median":0 ,"mode":0}
    num=0
    z=len(x)
    for i in x:
        num= num + i
    result["mean"]=float(num/z )

    x.sort()
    if z%2 !=0:
        pos= (z+1)/2
        ind= z//2
        result["median"]=float(x[ind])
    else:
        pos=(z/2)
        sop=(z/2)+1
        avg=(x[(z//2)-1]+x[(z//2)])/2
        result["median"]=float(avg)

    counts=Counter(x)
    max_freq= max(counts.values())

    modes=[num for num,freq in counts.items() if freq==max_freq]

    result['mode']=float(min(modes))
    return result    