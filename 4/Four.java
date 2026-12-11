import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;

public class Four {
    public static void main(String[] args) {
        System.out.println("answer part 1: " + partOne());
        System.out.println("answer part 2: " + partTwo());
    }

    private static int partOne() {
        Path filePath = Path.of("4/input.txt");

        try {
            String content = Files.readString(filePath, StandardCharsets.UTF_8);
            content.split("\n");
            int count = 0;
            for (String line : content.split("\n")) {
                count += countInstructions(line);
            }
            return count;

        } catch (IOException e) {
            e.printStackTrace();
        }
        return 0;
    }

    private static int countInstructions(String content) {
        String curString = "";
        for(int i = 0; i < content.length(); i++) {
            if (curString.equals("")) {
                curString += content.charAt(i);
            } else {
                int j = i;
                int k = 0;
                String tmpCurString = curString;
                while (j < content.length()) {
                    if (content.charAt(j) == tmpCurString.charAt(k) || content.charAt(j) == '?' || tmpCurString.charAt(k) == '?') {
                        if (tmpCurString.charAt(k) == '?') {
                            tmpCurString = tmpCurString.substring(0, k) + content.charAt(j) + tmpCurString.substring(k + 1);
                        }
                        k++;
                        j++;
                        if (j == content.length()) {
                            return curString.length();
                        }
                        if (k == curString.length()) {
                            k = 0;
                        }
                    } else {
                        break;
                    }
                }
                curString += content.charAt(i);
            }
        }
        return content.length();
    }

    private static int partTwo() {
        Path filePath = Path.of("4/input.txt");

        try {
            String content = Files.readString(filePath, StandardCharsets.UTF_8);
            content = content.replace("\n", "");
            return countInstructions(content);

        } catch (IOException e) {
            e.printStackTrace();
        }
        return 0;
    }
}
