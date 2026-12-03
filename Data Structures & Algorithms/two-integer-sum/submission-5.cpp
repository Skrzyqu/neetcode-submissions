class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> scores;
        for(int i = 0; i<nums.size();i++){
            int diff = target - nums[i];
            if(scores.count(diff)){
                return {scores[diff], i};
            }
            scores.insert({nums[i], i});
        }
    }
};
