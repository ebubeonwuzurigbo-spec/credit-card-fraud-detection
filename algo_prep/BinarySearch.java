public class BianrySearch{
    public static int findBlacklistedAccount(int[] accountIds, int targetId)
 {
    int left = 0;
    int right = (accountIds.length) -1;

    while (left <= right)
    {
        int mid = left+(right-left)/2;
        if (accountIds[mid] == targetId)
        {
            return mid;
        }

        else if (accountIds[mid] < targetId)
        {
            left=mid+1;

        }

        else if (accountIds[mid] > targetId)
        {
            right=mid-1;
        }



    }
    return -1;
 }

public static void main(String[] args)
 {
    int test1= findBlacklistedAccount(new int[]{101, 204, 309, 450, 882, 991}, 450);
    System.out.println(test1);

    int test2 = findBlacklistedAccount(new int[]{101, 204, 309, 450, 882, 991}, 101);
    System.out.println(test2);

    int test3 = findBlacklistedAccount(new int[]{101, 204, 309, 450, 882, 991}, 991);
    System.out.println(test3);

    int test4 = findBlacklistedAccount(new int[]{101, 204, 309, 450, 882, 991}, 500);
    System.out.println(test4);

    int test5 = findBlacklistedAccount(new int[]{42}, 42);
    System.out.println(test5);

    int test6 = findBlacklistedAccount(new int[]{}, 42);
    System.out.println(test6);
 }

}


