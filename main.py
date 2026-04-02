#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <string>
#include <algorithm>
#include <random>

using namespace std;

// Structure to hold our CSV data
struct Place {
    string state, city, spot, category, price, rating, desc, dish;
};

// Function to read the CSV file
vector<Place> load_data(const string& filename) {
    vector<Place> places;
    ifstream file(filename);
    string line, word;

    if (!file.is_open()) {
        cout << "🚨 Error: Could not open " << filename << endl;
        return places;
    }

    // Skip the header row
    getline(file, line);

    while (getline(file, line)) {
        stringstream s(line);
        Place p;
        
        // Simple CSV parsing (Note: Doesn't handle commas inside quotes)
        getline(s, p.state, ',');
        getline(s, p.city, ',');
        getline(s, p.spot, ',');
        getline(s, p.category, ',');
        getline(s, p.price, ',');
        getline(s, p.rating, ',');
        getline(s, p.desc, ',');
        getline(s, p.dish, ',');

        places.push_back(p);
    }
    return places;
}

int main() {
    cout << "🌍 Pro Smart Travel Planner (C++ Engine)\n";
    cout << "========================================\n";

    vector<Place> all_places = load_data("travel_data.csv");
    if (all_places.empty()) return 1;

    // Get User Input
    string target_state, budget, category;
    int num_days;

    cout << "Enter Destination State (e.g., Goa): ";
    getline(cin, target_state);

    cout << "Number of Days: ";
    cin >> num_days;
    cin.ignore(); // Clear newline

    cout << "Budget Preference (Any, Cheap, Mid-range, Expensive): ";
    getline(cin, budget);

    cout << "Primary Interest (Mix, Nature, Heritage, Religious, Food): ";
    getline(cin, category);

    // 1. Filter by State
    vector<Place> state_places;
    for (const auto& p : all_places) {
        if (p.state == target_state) {
            // 2. Filter by Budget
            if (budget == "Any" || p.price == budget) {
                state_places.push_back(p);
            }
        }
    }

    // 3. Shuffle and Prioritize Category
    random_device rd;
    mt19937 g(rd());
    
    vector<Place> pref_places, other_places, final_pool;
    if (category != "Mix") {
        for (const auto& p : state_places) {
            if (p.category == category) pref_places.push_back(p);
            else other_places.push_back(p);
        }
        shuffle(pref_places.begin(), pref_places.end(), g);
        shuffle(other_places.begin(), other_places.end(), g);
        
        final_pool.insert(final_pool.end(), pref_places.begin(), pref_places.end());
        final_pool.insert(final_pool.end(), other_places.begin(), other_places.end());
    } else {
        shuffle(state_places.begin(), state_places.end(), g);
        final_pool = state_places;
    }

    // 4. Generate Itinerary
    cout << "\n🚀 Generating your " << num_days << "-day trip to " << target_state << "...\n\n";
    
    int current_index = 0;
    int places_per_day = 3;
    int total_available = final_pool.size();

    for (int day = 1; day <= num_days; ++day) {
        cout << "📅 DAY " << day << "\n";
        cout << "-----------------------\n";
        for (int i = 0; i < places_per_day; ++i) {
            if (current_index < total_available) {
                Place p = final_pool[current_index++];
                cout << "📍 " << p.spot << " (" << p.city << ")\n";
                cout << "   ⭐ " << p.rating << "/5.0 | 🏷️ " << p.category << "\n";
                cout << "   🍽️ Must Try: " << p.dish << "\n\n";
            }
        }
    }

    return 0;
}