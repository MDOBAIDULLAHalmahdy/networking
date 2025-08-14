#include <bits/stdc++.h>
using namespace std;
string bitStuff(const string &data) {
    string stuffed;
    int count = 0;
    for (char bit : data) {
        stuffed.push_back(bit);
        if (bit == '1') {
            count++;
            if (count == 5) { 
                stuffed.push_back('0');
                count = 0;
            }
        } else {
            count = 0;
        }
    }
    return stuffed;
}
string bitUnstuff(const string &stuffed) {
    string unstuffed;
    int count = 0, cnt=0;
    for (size_t i = 0; i < stuffed.size(); i++) {
        unstuffed.push_back(stuffed[i]);
        cnt++;
        if(cnt==8){unstuffed.push_back(' '); cnt=0;}

        if (stuffed[i] == '1') {
            count++;
            if (count == 5 && i + 1 < stuffed.size() && stuffed[i + 1] == '0') {
                i++;
                count = 0;
            }
        } else {
            count = 0;
        }
    }
    return unstuffed;
}
int main() {
   cout<<"== bit stuffing program ==\n";
   cout<<"Enter space-separated binary sequences: ";
   string input; getline(cin,input);
   string data,token;
   regex binPattern("^[01]+$");
   istringstream stream(input);
   while(stream >> token){
    if(!regex_match(token, binPattern)){
        cerr<<"Invalid bit sequence: "<<token<<endl;
        return 0;
    }
    data.append(token);
   }
   string stuffed = bitStuff(data);
   cout<<"Stuffed bits: "<<stuffed<<endl;

   string original = bitUnstuff(stuffed);
   cout<<"Original bits: "<<original<<endl;
}
