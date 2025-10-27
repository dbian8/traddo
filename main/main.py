#-------------------------------------------------------------------------------------------------------
#-------------------------------------------------------------------------------------------------------
#-------------------------TRADDO APP
#-------------------------------------------------------------------------------------------------------
#-------------------------------------------------------------------------------------------------------
#-------------------------------------------------------------------------------------------------------
#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Prezzi minuto‑a‑minuto di una criptovaluta (es. BTC/USDT).
- Recupera i candlestick 1‑minuto da Binance
- Aggiorna il DataFrame ad ogni minuto
- Ricostruisce un grafico semplice (solo chiusura)
"""
#from config import config.xml

import sys, os
sys.path.append(os.path.abspath('C:/Users/bianc/traddo'))


from interface import interface


#------------------------- HISTORICS AND MODELS STRUCTURE UPDATING



#------------------------- GETTING THE BALANCE AND DATA



#------------------------- CORE FUNCTIONS - ANALYSIS OF THE CURRENT CRYPTO STATUS





#------------------------- CORE FUNCTIONS - EVALUATION OF BEST CRYPTO TO BUY



#------------------------- CORE FUNCTIONS - BUY TRANSACTION




#------------------------- MONITORING FUNCTION




#------------------------- SELLING TRANSACTIONS



#------------------------- LAUNCHING TRADDO

if __name__ == "__main__":
    interface.launchInterface()
