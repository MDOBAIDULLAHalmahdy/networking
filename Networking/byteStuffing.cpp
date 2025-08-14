/* 
    *a program to implement byte stuffing techniques 
    for a given binary data stream,
    and demonstrate the unstuffing process to retrieve the original data.
*/
#include<bits/stdc++.h>
using namespace std;

const uint8_t FLAG = 0x7E;
const uint8_t ESC = 0x7D;

vector<uint8_t> byteStuff(const vector<uint8_t> &data){
    vector<uint8_t>stuffed;
    stuffed.push_back(FLAG);
    for(auto byte : data){
        if(byte == FLAG or byte == ESC){
            stuffed.push_back(ESC);
            stuffed.push_back(byte ^ 0x20);
        }
        else stuffed.push_back(byte);
    }
    stuffed.push_back(FLAG);
    return stuffed;
}

vector<uint8_t> byteUnstuff(const vector<uint8_t> &stuffed){
    vector<uint8_t> unstuffed;
    for(size_t i=1; i<stuffed.size()-1; ++i){
        if(stuffed[i]==ESC){
            unstuffed.push_back(stuffed[++i] ^ 0x20);
        }
        else unstuffed.push_back(stuffed[i]);
    }
    return unstuffed;
}

int main(){
        cout << "\n=== Byte Stuffing Program ===\n";
        cout<<"Enter space-separated hex bytes: ";
        vector<uint8_t> data;
        string s; getline(cin, s);
        regex hexPattern("^(0x)?[0-9A-Fa-f]{1,2}$");
        string token;
        istringstream stream(s);
        while (stream >> token) {
            if (!regex_match(token, hexPattern)) {
                cerr << "Invalid hex byte: " << token << "\n";
                return 0;
            }
            uint8_t byte = static_cast<uint8_t>(stoul(token, nullptr, 16));
            data.push_back(byte);
        }
        vector<uint8_t>stuffed = byteStuff(data);
        vector<uint8_t> original = byteUnstuff(stuffed);
        cout<<"Stuffed Data: ";
        for(auto byte : stuffed) cout<< hex << setw(2) << setfill('0') << uppercase <<(int)byte <<" ";
        cout<<endl;
        
        cout<<"Restored original data: ";
        for(auto byte : original) cout<< hex << setw(2) << setfill('0') << uppercase <<(int)byte <<" ";
        cout<<endl;
}