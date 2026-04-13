#include <stdio.h>
#include <stdlib.h>

#define MAX_STEPS 200
#define SHORT_WINDOW 5
#define LONG_WINDOW 20
#define INITIAL_BALANCE 100000  // in cents (fixed-point)

// Fixed-point money type (accuracy)
typedef long long money_t;

// ======================= AGENT =======================
typedef struct {
    int id;
    money_t balance;
    int holdings;
} Agent;

// ======================= MARKET =======================
typedef struct {
    double prices[MAX_STEPS];
    int size;
} Market;

// ======================= UTIL =======================
double moving_average(double *prices, int start, int window) {
    double sum = 0.0;
    for (int i = 0; i < window; i++) {
        sum += prices[start - i];
    }
    return sum / window;
}

// ======================= STRATEGY =======================
void decide(Agent *agent, double short_ma, double long_ma, double price) {

    money_t price_cents = (money_t)(price * 100);

    // BUY signal
    if (short_ma > long_ma && agent->balance >= price_cents) {
        agent->holdings += 1;
        agent->balance -= price_cents;
    }
    // SELL signal
    else if (short_ma < long_ma && agent->holdings > 0) {
        agent->holdings -= 1;
        agent->balance += price_cents;
    }
}

// ======================= MARKET GENERATION =======================
void generate_market(Market *market) {
    double price = 100.0;

    for (int i = 0; i < MAX_STEPS; i++) {
        double change = (rand() % 10 - 5) * 0.5; // random walk
        price += change;

        if (price < 1) price = 1; // avoid invalid values

        market->prices[i] = price;
    }
    market->size = MAX_STEPS;
}

// ======================= BACKTEST =======================
void backtest(Market *market, Agent *agent) {

    for (int i = LONG_WINDOW; i < market->size; i++) {

        double short_ma = moving_average(market->prices, i, SHORT_WINDOW);
        double long_ma  = moving_average(market->prices, i, LONG_WINDOW);

        decide(agent, short_ma, long_ma, market->prices[i]);
    }
}

// ======================= REPORT =======================
void report(Agent *agent, double final_price) {

    money_t holdings_value = agent->holdings * (money_t)(final_price * 100);
    money_t total = agent->balance + holdings_value;

    printf("\n===== FINAL REPORT =====\n");
    printf("Agent ID: %d\n", agent->id);
    printf("Balance: %.2f\n", agent->balance / 100.0);
    printf("Holdings: %d\n", agent->holdings);
    printf("Final Price: %.2f\n", final_price);
    printf("Total Value: %.2f\n", total / 100.0);
}

// ======================= EXPORTED FUNCTIONS =======================
// Initialize and run a complete backtest simulation
typedef struct {
    double balance;
    int holdings;
    double final_price;
    double total_value;
} BacktestResult;

BacktestResult* run_backtest(int seed, int agent_id) {
    srand(seed);

    Market *market = (Market *)malloc(sizeof(Market));
    Agent *agent = (Agent *)malloc(sizeof(Agent));
    BacktestResult *result = (BacktestResult *)malloc(sizeof(BacktestResult));

    generate_market(market);

    agent->id = agent_id;
    agent->balance = INITIAL_BALANCE;
    agent->holdings = 0;

    backtest(market, agent);

    double final_price = market->prices[market->size - 1];
    money_t holdings_value = agent->holdings * (money_t)(final_price * 100);
    money_t total = agent->balance + holdings_value;

    result->balance = agent->balance / 100.0;
    result->holdings = agent->holdings;
    result->final_price = final_price;
    result->total_value = total / 100.0;

    free(market);
    free(agent);

    return result;
}

// Free the result
void free_result(BacktestResult *result) {
    if (result) {
        free(result);
    }
}

// Main function for direct execution
int main() {
    BacktestResult *result = run_backtest(42, 1);

    printf("\n===== FINAL REPORT =====\n");
    printf("Agent ID: 1\n");
    printf("Balance: %.2f\n", result->balance);
    printf("Holdings: %d\n", result->holdings);
    printf("Final Price: %.2f\n", result->final_price);
    printf("Total Value: %.2f\n", result->total_value);

    free_result(result);
    return 0;
}