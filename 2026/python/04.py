def get_min_instruction_length(instr):

    for chunk_size in range(1, len(instr)):

        padded_chunks = [instr[n:n+chunk_size].ljust(chunk_size, '?') for n in range(0,len(instr),chunk_size)]
        possible = True

        for i in (range(chunk_size)):
            if len({chunk[i] for chunk in padded_chunks if chunk[i] != '?'}) > 1:
                possible = False
                break

        if possible:
            return chunk_size

    return len(instr)


def main(filepath):

    instructions = [instr := open(filepath).read().split('\n'), [''.join(instr)]]

    return tuple(sum(get_min_instruction_length(i) for i in instr) for instr in instructions)


print(main('04.txt'))