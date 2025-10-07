from flask import Flask, render_template, request, jsonify, session
import json
import random

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dsa-practice-key'

# DSA Questions Database
DSA_QUESTIONS = {
    'c': [
        {
            'id': 1,
            'title': 'Two Sum',
            'difficulty': 'Easy',
            'problem': 'Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.',
            'example': 'Input: nums = [2,7,11,15], target = 9\nOutput: [0,1]',
            'solution': '''int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    int* result = (int*)malloc(2 * sizeof(int));
    *returnSize = 2;
    
    for (int i = 0; i < numsSize - 1; i++) {
        for (int j = i + 1; j < numsSize; j++) {
            if (nums[i] + nums[j] == target) {
                result[0] = i;
                result[1] = j;
                return result;
            }
        }
    }
    return NULL;
}'''
        },
        {
            'id': 2,
            'title': 'Reverse Integer',
            'difficulty': 'Medium',
            'problem': 'Given a signed 32-bit integer x, return x with its digits reversed.',
            'example': 'Input: x = 123\nOutput: 321',
            'solution': '''int reverse(int x) {
    long result = 0;
    while (x != 0) {
        result = result * 10 + x % 10;
        x /= 10;
    }
    return (result > INT_MAX || result < INT_MIN) ? 0 : result;
}'''
        }
    ],
    'cpp': [
        {
            'id': 1,
            'title': 'Valid Parentheses',
            'difficulty': 'Easy',
            'problem': 'Given a string s containing just the characters \'(\', \')\', \'{\', \'}\', \'[\' and \']\', determine if the input string is valid.',
            'example': 'Input: s = "()"\nOutput: true',
            'solution': '''bool isValid(string s) {
    stack<char> st;
    for (char c : s) {
        if (c == '(' || c == '{' || c == '[') {
            st.push(c);
        } else {
            if (st.empty()) return false;
            char top = st.top();
            st.pop();
            if ((c == ')' && top != '(') ||
                (c == '}' && top != '{') ||
                (c == ']' && top != '[')) {
                return false;
            }
        }
    }
    return st.empty();
}'''
        },
        {
            'id': 2,
            'title': 'Merge Two Sorted Lists',
            'difficulty': 'Easy',
            'problem': 'You are given the heads of two sorted linked lists list1 and list2. Merge the two lists in a sorted list.',
            'example': 'Input: list1 = [1,2,4], list2 = [1,3,4]\nOutput: [1,1,2,3,4,4]',
            'solution': '''ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
    ListNode dummy(0);
    ListNode* current = &dummy;
    
    while (list1 && list2) {
        if (list1->val <= list2->val) {
            current->next = list1;
            list1 = list1->next;
        } else {
            current->next = list2;
            list2 = list2->next;
        }
        current = current->next;
    }
    
    current->next = list1 ? list1 : list2;
    return dummy.next;
}'''
        }
    ],
    'python': [
        {
            'id': 1,
            'title': 'Palindrome Number',
            'difficulty': 'Easy',
            'problem': 'Given an integer x, return true if x is palindrome integer.',
            'example': 'Input: x = 121\nOutput: true',
            'solution': '''def isPalindrome(x):
    if x < 0:
        return False
    
    original = x
    reversed_num = 0
    
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10
    
    return original == reversed_num'''
        },
        {
            'id': 2,
            'title': 'Binary Search',
            'difficulty': 'Easy',
            'problem': 'Given an array of integers nums which is sorted in ascending order, and an integer target, write a function to search target in nums.',
            'example': 'Input: nums = [-1,0,3,5,9,12], target = 9\nOutput: 4',
            'solution': '''def search(nums, target):
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1'''
        }
    ],
    'java': [
        {
            'id': 1,
            'title': 'Roman to Integer',
            'difficulty': 'Easy',
            'problem': 'Roman numerals are represented by seven different symbols: I, V, X, L, C, D and M. Convert a roman numeral to an integer.',
            'example': 'Input: s = "III"\nOutput: 3',
            'solution': '''public int romanToInt(String s) {
    Map<Character, Integer> map = new HashMap<>();
    map.put('I', 1);
    map.put('V', 5);
    map.put('X', 10);
    map.put('L', 50);
    map.put('C', 100);
    map.put('D', 500);
    map.put('M', 1000);
    
    int result = 0;
    for (int i = 0; i < s.length(); i++) {
        if (i < s.length() - 1 && map.get(s.charAt(i)) < map.get(s.charAt(i + 1))) {
            result -= map.get(s.charAt(i));
        } else {
            result += map.get(s.charAt(i));
        }
    }
    return result;
}'''
        },
        {
            'id': 2,
            'title': 'Longest Common Prefix',
            'difficulty': 'Easy',
            'problem': 'Write a function to find the longest common prefix string amongst an array of strings.',
            'example': 'Input: strs = ["flower","flow","flight"]\nOutput: "fl"',
            'solution': '''public String longestCommonPrefix(String[] strs) {
    if (strs == null || strs.length == 0) return "";
    
    String prefix = strs[0];
    for (int i = 1; i < strs.length; i++) {
        while (strs[i].indexOf(prefix) != 0) {
            prefix = prefix.substring(0, prefix.length() - 1);
            if (prefix.isEmpty()) return "";
        }
    }
    return prefix;
}'''
        }
    ]
}

# Generate 100 questions for each language by repeating and modifying
def generate_questions():
    for lang in DSA_QUESTIONS:
        base_questions = DSA_QUESTIONS[lang].copy()
        questions = []
        
        for i in range(100):
            base_q = base_questions[i % len(base_questions)]
            question = base_q.copy()
            question['id'] = i + 1
            
            # Add variety to questions
            if i >= len(base_questions):
                question['title'] = f"{base_q['title']} - Variant {i // len(base_questions) + 1}"
                question['problem'] = f"[Advanced] {base_q['problem']}"
            
            questions.append(question)
        
        DSA_QUESTIONS[lang] = questions

generate_questions()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/practice/<language>')
def practice(language):
    if language not in DSA_QUESTIONS:
        return "Language not supported", 404
    
    questions = DSA_QUESTIONS[language]
    return render_template('practice.html', language=language, total_questions=len(questions))

@app.route('/api/question/<language>/<int:question_id>')
def get_question(language, question_id):
    if language not in DSA_QUESTIONS:
        return jsonify({'error': 'Language not supported'}), 404
    
    questions = DSA_QUESTIONS[language]
    if question_id < 1 or question_id > len(questions):
        return jsonify({'error': 'Question not found'}), 404
    
    question = questions[question_id - 1]
    return jsonify({
        'id': question['id'],
        'title': question['title'],
        'difficulty': question['difficulty'],
        'problem': question['problem'],
        'example': question['example']
    })

@app.route('/api/solution/<language>/<int:question_id>')
def get_solution(language, question_id):
    if language not in DSA_QUESTIONS:
        return jsonify({'error': 'Language not supported'}), 404
    
    questions = DSA_QUESTIONS[language]
    if question_id < 1 or question_id > len(questions):
        return jsonify({'error': 'Question not found'}), 404
    
    question = questions[question_id - 1]
    return jsonify({
        'solution': question['solution']
    })

if __name__ == '__main__':
    app.run(debug=True)
