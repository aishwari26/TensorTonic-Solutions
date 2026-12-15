import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    
    # result={"variance":0 ,"standard_deviation":0}
    # num=0
    # for i in x:
    #     num=num +i
    # mea= float(num/len(x))

    # summ=0
    # for i in x:
    #     devi= i-mea
    #     squ=devi*devi
    #     summ=summ+squ
    # div=float(summ/(len(x)-1))
    # result["variance"]=div

    # stdd=float(np.sqrt(div))
    # result["standard_deviation"]=stdd

    # return result


    #using numpy approach

    result={"variance":0 ,"standard_deviation":0}
    y = np.asarray(x, dtype=float)
    mea = float(np.mean(y))
    devi = y - mea
    sqr = devi * devi
    summ=np.sum(sqr)
    div=float(summ/(len(y)-1))
    result["variance"]=div

    std=float(np.sqrt(div))
    result["standard_deviation"]=std
    return result