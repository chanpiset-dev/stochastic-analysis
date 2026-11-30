# Chapter 27 worked market verification

This addresses the author's observation that the chapter read like consecutive definitions and results. One model with two terminal states now connects the opening sections. It also supplies the replicated payoff at the opening of Chapter 28.

| Step | Exact calculation |
| --- | --- |
| Account units | The account costs 1 and pays 2. The risky asset costs 2 and pays 2 or 6. The discounted prices are 2 initially and 1 or 3 at the next date. |
| Zero-capital gain | For a constant holding H, the account holding −2H finances the purchase. Terminal discounted gains are −H and H. Every nonzero H has a loss in one state of positive probability. |
| Arbitrage variant | Changing the initial risky price to 1 produces gains 0 and 2 from one share financed by the account. |
| Equivalent law | The reference expectation is 3/2. Martingale pricing with upper-state weight q needs 1+2q=2, hence q=1/2. Both states are retained. The alternative price 1 forces q=0, incompatible with equivalence. |
| Generalization | On each date the discounted account contribution cancels. Payoff differences produce predictable gains. The finite-state theorem uses a positive separating vector and tests conditional identities on preceding events. |
| Continuous-time scope | The Black–Scholes-type example constructs an equivalent law through a drift shift and shows that the bounded predictable gains are square-integrable martingales there. The finite-state separation equivalence does not establish a continuous-time equivalence. |
| Replication link | In Chapter 28, holdings −1/2 in the account and 1/2 in the stock yield 0 and 1 in the two states. The initial cost is 1/2. |

The Chapter 27 figure uses a separate continuous model and retains the reference-measure moment and quartile formulas. Its account-rate control changes the discounting, while the time control moves along these curves at the chosen parameter values. The Gaussian quartiles are analytical quantities evaluated by the script.

The arithmetic was checked using exact rational calculations. [Executable check](check_market.py) [Log](market-arithmetic.log)
