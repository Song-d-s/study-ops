class Solution {
public:
    vector<int> solveEquations(vector<vector<int>>& arr) {
        double a[3][4];
        const double eps = 1e-9;
        int rank = 0;

        for (int i = 0; i < 3; i++)
            for (int j = 0; j < 4; j++)
                a[i][j] = arr[i][j];

        for (int col = 0; col < 3; col++) {
            int pivot = rank;

            for (int i = rank; i < 3; i++) {
                if (abs(a[i][col]) > abs(a[pivot][col]))
                    pivot = i;
            }

            if (abs(a[pivot][col]) < eps)
                continue;

            swap(a[rank], a[pivot]);

            double div = a[rank][col];

            for (int j = 0; j < 4; j++)
                a[rank][j] /= div;

            for (int i = 0; i < 3; i++) {
                if (i == rank) continue;

                double factor = a[i][col];

                for (int j = 0; j < 4; j++)
                    a[i][j] -= factor * a[rank][j];
            }

            rank++;
        }

        for (int i = rank; i < 3; i++) {
            if (abs(a[i][3]) > eps)
                return {0};
        }

        if (rank < 3)
            return {1};

        return {
            (int)floor(a[0][3] + eps),
            (int)floor(a[1][3] + eps),
            (int)floor(a[2][3] + eps)
        };
    }
};
